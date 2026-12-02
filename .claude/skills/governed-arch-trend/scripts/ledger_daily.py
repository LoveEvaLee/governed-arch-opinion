"""원장 데일리 — 승인 후보를 원장에 넣고, 바뀐 칸을 승인 대기로 올리고, 승인된 칸으로 사실표를 만든다.
(docs/근거원장_설계.md 5~8절 · 12절 5단계)

  prep [날짜]        오늘 넣을 승인 후보 목록 _data/ledger/todo/{날짜}.json (원문 본문 확보 포함)
  ingest [날짜]      추출 결과 _data/ledger/extract/{날짜}.json 을 검사 → 규칙 엔진 → claims.jsonl 덧붙임
                     → 바뀐 칸을 _data/ledger/pending.json 에 올림 (확인만 있는 칸은 승인 없이 반영)
  check-summaries    pending 칸의 요약 제안(_data/ledger/proposals.json)을 검사
  decide-cell KEY approve|reject     바뀐 칸 승인 · 반려 (승인함이 부른다)
  decide-conflict CLAIM              충돌 칸에서 CLAIM을 현재 사실로 고른다 (나머지는 superseded)
  build              원장 + 승인된 요약 → 공개 저장소 facts/*.json → refs 렌더 (맥에서만 — VM은 공개 저장소를 쓰지 않는다)

판정은 ledger.py가 한다. AI는 추출(extract.sh)과 요약 제안(summarize.sh)만 한다.
"""
import collections
import datetime as dt
import json
import pathlib
import sys

import ledger as L
from common import DATA, REPO, load, save

LD = DATA / "ledger"
CLAIMS, SOURCES = LD / "claims.jsonl", LD / "sources.jsonl"
PENDING, PROPOSALS, INGESTED = LD / "pending.json", LD / "proposals.json", LD / "ingested.json"
FACTS = REPO / "facts"
TODAY = dt.date.today()


def options_by_area():
    out = {}
    for p in FACTS.glob("*.json"):
        f = load(p)
        out[f["area"]] = {o["name"] for o in f["options"]}
    return out


def state():
    return L.latest(L.read_jsonl(CLAIMS), "claim")


def approved_candidates():
    """승인함 기준 승인(자동 · 유경)된 후보 — review_server의 분류를 그대로 쓴다."""
    import review_server
    return [x for x in review_server.collect()["items"] if x["group"] in ("auto_approve", "human_approved")]


# ── prep ─────────────────────────────────────────────────────────────────────
def prep(date):
    done = set(load(INGESTED, []))
    todo = []
    for x in approved_candidates():
        if x["id"] in done or not x.get("option"):
            continue  # 새 선택지는 원장 밖(선택지 결정 대기)
        page = DATA / "pages" / x["date"] / f"{x['id']}.txt"
        if not page.exists():
            from review_fetch import fetch_text
            t = fetch_text(x["url"])
            if t:
                page.parent.mkdir(parents=True, exist_ok=True)
                page.write_text(f"URL: {x['url']}\n\n{t[:60000]}\n", encoding="utf-8")
        todo.append(dict(x, page=str(page) if page.exists() else None))
    save(LD / "todo" / f"{date}.json", todo)
    print(f"[ledger prep] {date} 원장에 넣을 승인 후보 {len(todo)}건 (원문 없음 {sum(1 for t in todo if not t['page'])})")
    print(f"TODO={len(todo)}")


# ── ingest ───────────────────────────────────────────────────────────────────
def cell_key(c):
    return f"{c['option']}|{c['item']}"


def ingest(date):
    ex = load(LD / "extract" / f"{date}.json")
    if not ex:
        print(f"[ledger ingest] {date} 추출 결과 없음 — 생략"); return
    opts = options_by_area()
    todo = {t["url"]: t for t in load(LD / "todo" / f"{date}.json", [])}
    known_src = {s["src"] for s in L.read_jsonl(SOURCES)}
    new_src = []
    for s in ex.get("sources", []):
        L.validate_source(s)
        if s["src"] not in known_src:
            new_src.append(s); known_src.add(s["src"])
    srcs = {s["src"]: s for s in L.read_jsonl(SOURCES) + new_src}
    def with_url(rows):  # 판정이 '같은 원문'을 알아보게 출처 URL을 붙인다(원장에는 쓰지 않는다)
        return [dict(r, src_url=srcs.get(r["src"], {}).get("url", "").split("#")[0].rstrip("/")) for r in rows]
    cur = with_url(state())
    rows_all, rejected, outcome = [], [], collections.Counter()
    pending = load(PENDING, {})
    for c in sorted(ex.get("claims", []), key=lambda c: (c.get("effective") or "", c["claim"])):
        c = dict(c, status="current", publisher=srcs.get(c["src"], {}).get("publisher"))
        try:
            L.validate_claim(c, opts.get(c["area"], set()) | {c["option"]})
        except L.SchemaError as e:
            rejected.append((c.get("claim"), str(e))); continue
        url = srcs[c["src"]]["url"]
        page = (todo.get(url) or {}).get("page")
        text = pathlib.Path(page).read_text() if page and pathlib.Path(page).exists() else ""
        if not L.quote_found(c["quote"], text):
            rejected.append((c["claim"], "인용을 원문에서 못 찾음")); continue
        c["src_url"] = url.split("#")[0].rstrip("/")
        r, rows = L.apply(c, cur, opts.get(c["area"], set()), TODAY)
        rows = [{k: v for k, v in x.items() if k != "src_url"} for x in rows]
        rows_all += rows
        cur = with_url(L.latest(L.read_jsonl(CLAIMS) + rows_all, "claim"))
        outcome[r["outcome"]] += 1
        if r["outcome"] in ("add", "update", "weak_update", "conflict"):
            k = cell_key(c)
            p = pending.setdefault(k, {"area": c["area"], "since": str(TODAY), "claims": [], "kinds": []})
            p["claims"].append(c["claim"]); p["kinds"].append(r["outcome"])
    if new_src:
        L.append_jsonl(SOURCES, new_src)
    if rows_all:
        L.append_jsonl(CLAIMS, rows_all)
    save(PENDING, pending)
    done = set(load(INGESTED, [])) | {t["id"] for t in todo.values()}
    save(INGESTED, sorted(done))
    print(f"[ledger ingest] {date} 출처 +{len(new_src)} · 판정 {dict(outcome)} · 탈락 {len(rejected)} · 바뀐 칸 대기 {len(pending)}")
    for r in rejected[:20]:
        print("   탈락", r)


# ── 요약 제안 검사 ───────────────────────────────────────────────────────────
def check_summaries():
    st = {c["claim"]: c for c in state()}
    props, pending = load(PROPOSALS, {}), load(PENDING, {})
    bad = 0
    for k in list(props):
        o, i = k.split("|")
        cell = [c for c in st.values() if c["option"] == o and c["item"] == i]
        probs = L.check_summary(props[k]["summary"], cell)
        props[k]["problems"] = probs
        bad += bool(probs)
    save(PROPOSALS, props)
    print(f"[ledger summaries] 제안 {len(props)} · 문제 있는 칸 {bad} · 대기 칸 {len(pending)}")


# ── 결정 (승인함이 부른다) ───────────────────────────────────────────────────
def decide_cell(key, action):
    pending, props = load(PENDING, {}), load(PROPOSALS, {})
    if key not in pending:
        return False, "대기 칸 아님"
    if action == "approve":
        prop = props.get(key)
        if not prop or prop.get("problems"):
            return False, "검사를 통과한 요약 제안이 없다"
        approved = load(LD / "summaries.json", {})
        approved[key] = {"summary": prop["summary"], "approved": str(TODAY)}
        save(LD / "summaries.json", approved)
    elif action == "reject":
        rows = [dict(c, status="rejected", decided_by="유경", added=str(TODAY))
                for c in state() if c["claim"] in pending[key]["claims"]]
        L.append_jsonl(CLAIMS, rows)
    else:
        return False, "잘못된 동작"
    pending.pop(key); props.pop(key, None)
    save(PENDING, pending); save(PROPOSALS, props)
    append_decision({"kind": "cell", "key": key, "action": action})
    return True, "저장"


def decide_conflict(winner):
    st = {c["claim"]: c for c in state()}
    w = st.get(winner)
    if not w or w["status"] != "conflict":
        return False, "충돌 중인 주장이 아님"
    rows = [dict(w, status="current", conflict_with=[], decided_by="유경", added=str(TODAY))]
    for cid in w.get("conflict_with", []) + [c["claim"] for c in st.values() if winner in (c.get("conflict_with") or [])]:
        if cid in st and cid != winner and st[cid]["status"] == "conflict":
            rows.append(dict(st[cid], status="superseded", superseded_by=winner, decided_by="유경", added=str(TODAY)))
    L.append_jsonl(CLAIMS, rows)
    pending = load(PENDING, {})
    pending.setdefault(cell_key(w), {"area": w["area"], "since": str(TODAY), "claims": [winner], "kinds": ["conflict_resolved"]})
    save(PENDING, pending)
    append_decision({"kind": "conflict", "winner": winner})
    return True, "저장 — 칸 요약 다시 쓰기 대기"


def append_decision(r):
    with open(DATA / "decisions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(dict(r, at=dt.datetime.now().isoformat(timespec="seconds"), by="유경"), ensure_ascii=False) + "\n")


# ── build: 원장 → facts → refs (맥) ──────────────────────────────────────────
def build():
    st = state()
    for c in st:
        if c["status"] == "current" and c["item"].startswith("trend.") and L.is_expired(c, TODAY, c["area"]):
            c["status"] = "expired"
    srcs = {s["src"]: s for s in L.read_jsonl(SOURCES)}
    approved = load(LD / "summaries.json", {})
    pending = load(PENDING, {})
    for p in FACTS.glob("*.json"):
        f = load(p)
        old = {f"{c['option']}|{c['item']}": c for c in f["cells"]}
        cells = []
        for o in f["options"]:
            for i in L.ITEMS:
                k = f"{o['name']}|{i}"
                c = L.build_cell(o["name"], i, st, TODAY)
                prev = old.get(k, {})
                summary = (approved.get(k) or {}).get("summary") or prev.get("summary", "")
                if k in pending:  # 승인 전에는 이전 칸을 그대로 보여 준다
                    c = dict(prev) if prev else c
                    c["pending"] = True
                else:
                    cur = c["current"]
                    c.update(summary=summary if cur else "", empty_reason=prev.get("empty_reason"),
                             last_changed=max((x.get("effective") or "" for x in st if x["claim"] in cur), default=None),
                             all_sources=sorted({x["src"] for x in st if x["claim"] in cur}))
                cells.append(c)
        cl = [c for c in st if c["area"] == f["area"]]
        used = {s for c in cells for s in c.get("all_sources", [])}
        f.update(updated=str(TODAY), cells=cells, sources={k: srcs[k] for k in sorted(used) if k in srcs},
                 claims={c["claim"]: {k: c.get(k) for k in ("src", "option", "item", "fact_key", "statement", "quote", "value",
                                                            "effective", "grade", "reference", "status", "superseded_by")} for c in cl},
                 counts={"current": sum(c["status"] == "current" for c in cl), "superseded": sum(c["status"] == "superseded" for c in cl),
                         "conflict": sum(c["status"] == "conflict" for c in cl)})
        save(p, f)
    import render_refs
    for p in sorted(FACTS.glob("*.json")):
        render_refs.render(p.stem)
    print(f"[ledger build] facts {len(list(FACTS.glob('*.json')))}개 · refs 렌더 · 승인 대기 칸 {len(pending)}")


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    d = args[0] if args else str(TODAY)
    if cmd == "prep":
        prep(d)
    elif cmd == "ingest":
        ingest(d)
    elif cmd == "check-summaries":
        check_summaries()
    elif cmd == "decide-cell":
        print(decide_cell(args[0], args[1]))
    elif cmd == "decide-conflict":
        print(decide_conflict(args[0]))
    elif cmd == "build":
        build()
    else:
        sys.exit(__doc__)
