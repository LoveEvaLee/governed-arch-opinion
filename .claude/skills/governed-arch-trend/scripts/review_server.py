"""후보 승인 화면 — 모든 큐 노트를 한 화면에서 보고 승인 · 보류한다 (맥 전용, 127.0.0.1만).

GET  /            승인 화면(HTML)
GET  /api/data    후보 · 검수 · 분류 · 결정 · 반영 상태를 합친 JSON (요청마다 새로 읽는다)
POST /api/decide  {"date", "id", "action": "approve" | "hold" | "reset"}
                  큐 노트의 체크 줄을 고치고 _data/decisions.jsonl에 남긴다. reset이면 자동 분류로 되돌린다.

사용법: python3 review_server.py [--port 7360]
"""
import datetime as dt
import json
import re
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import triage
from common import DATA, QUEUE, load

PORT = int(sys.argv[sys.argv.index("--port") + 1]) if "--port" in sys.argv else 7360
LINE = re.compile(r"^- \[([ x\-])\] (반영|보류) · id `([0-9a-f]+)`(.*)$", re.M)


def applied_ids():
    a = load(DATA / "applied.json", [])
    if isinstance(a, dict):
        return set(a.keys()) | set(a.get("ids", []) if isinstance(a.get("ids"), list) else [])
    return {x if isinstance(x, str) else x.get("id") for x in a}


def collect():
    decided = triage.human_decided()
    applied = applied_ids()
    not_added = load(DATA / "not_added.json", {}) or {}
    ingested = set(load(DATA / "ledger" / "ingested.json", []) or []) - applied - set(not_added)
    items = []
    for p in sorted((DATA / "digests").glob("*.json"), reverse=True):
        date = p.stem
        dg = load(p) or {}
        tri = {r["id"]: r for r in (load(DATA / "triage" / f"{date}.json", {}) or {}).get("items", [])}
        for c in dg.get("candidates", []):
            t = tri.get(c["id"], {})
            if c["id"] in applied:
                group = "applied"
            elif c["id"] in not_added:
                group = "not_added"
            elif c["id"] in ingested:
                group = "ingested"
            elif decided.get(c["id"]) == "approve":
                group = "human_approved"
            elif decided.get(c["id"]) == "hold":
                group = "human_held"
            else:
                group = {"auto_approve": "auto_approve", "auto_hold": "auto_hold", "human": "human"}.get(t.get("status"), "untriaged")
            rv = t.get("review") or {}
            items.append({
                "date": date, "id": c["id"], "group": group,
                "reason": not_added[c["id"]]["reason"] if group == "not_added" else t.get("reason", "아직 분류 안 됨"),
                "area": c.get("area"), "kind": c.get("kind"), "option": c.get("option"),
                "title": c.get("title_ko"), "url": c.get("url"), "source": c.get("source_name"),
                "date_info": c.get("date_info"), "grade": c.get("grade"), "grade_claim": c.get("grade_claim"),
                "summary": c.get("summary_ko"), "why": c.get("why_ko"), "axes": c.get("axes", []),
                "related": c.get("related_evidence"), "files": c.get("files", []),
                "review_note": rv.get("note", ""), "review_verdict": rv.get("verdict"),
            })
    return {"generated": dt.datetime.now().isoformat(timespec="minutes"), "items": items}


def decide(date, cid, action):
    if action not in ("approve", "hold", "reset") or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date or "") \
            or not re.fullmatch(r"[0-9a-f]+", cid or ""):
        return False, "잘못된 요청"
    qp = QUEUE / f"{date}.md"
    if not qp.exists():
        return False, "큐 노트 없음"
    with open(DATA / "decisions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": dt.datetime.now().isoformat(timespec="seconds"), "date": date, "id": cid,
                            "action": action, "by": "유경"}, ensure_ascii=False) + "\n")
    if action == "reset":
        triage.triage_date(date, triage.human_decided())
        return True, "자동 분류로 되돌림"
    new_line = (f"- [x] 반영 · id `{cid}` · 유경 승인" if action == "approve"
                else f"- [-] 보류 · id `{cid}` · 유경 보류")
    text = qp.read_text(encoding="utf-8")
    out, n = LINE.subn(lambda m: new_line if m.group(3) == cid else m.group(0), text)
    if n:
        qp.write_text(out, encoding="utf-8")
    return True, "저장"


def ledger_data():
    """바뀐 칸(승인 대기)과 충돌 칸 — 원장 · 제안 · 사실표에서."""
    import ledger as L
    import ledger_daily as LDY
    st = {c["claim"]: c for c in LDY.state()}
    srcs = {s["src"]: s for s in L.read_jsonl(LDY.SOURCES)}
    pending, props = load(LDY.PENDING, {}) or {}, load(LDY.PROPOSALS, {}) or {}
    facts_cells = {}
    for p in LDY.FACTS.glob("*.json"):
        for c in (load(p) or {}).get("cells", []):
            facts_cells[f"{c['option']}|{c['item']}"] = c

    def claim_view(cid):
        c = st.get(cid, {})
        s = srcs.get(c.get("src"), {})
        return {"claim": cid, "statement": c.get("statement"), "quote": c.get("quote"), "effective": c.get("effective"),
                "grade": c.get("grade"), "status": c.get("status"), "url": s.get("url"), "source": s.get("title")}
    cells = []
    for k, p in pending.items():
        o, i = k.split("|")
        prop = props.get(k, {})
        cells.append({"key": k, "option": o, "item": i, "name": L.ITEMS[i][1], "axis": L.ITEMS[i][0], "since": p.get("since"),
                      "kinds": p.get("kinds", []), "old": (facts_cells.get(k) or {}).get("summary", ""),
                      "new": prop.get("summary"), "problems": prop.get("problems", []),
                      "claims": [claim_view(c) for c in p.get("claims", [])]})
    conflicts, seen = [], set()
    for c in st.values():
        if c["status"] != "conflict" or c["claim"] in seen:
            continue
        group = {c["claim"]} | set(c.get("conflict_with") or [])
        group |= {x["claim"] for x in st.values() if x["status"] == "conflict" and set(x.get("conflict_with") or []) & group}
        seen |= group
        conflicts.append({"key": f"{c['option']}|{c['item']}", "option": c["option"], "name": L.ITEMS[c["item"]][1],
                          "axis": L.ITEMS[c["item"]][0], "claims": [claim_view(x) for x in sorted(group)]})
    return {"cells": cells, "conflicts": conflicts}


def ledger_decide(req):
    import ledger_daily as LDY
    if req.get("kind") == "cell":
        ok, msg = LDY.decide_cell(req.get("key"), req.get("action"))
    elif req.get("kind") == "conflict":
        ok, msg = LDY.decide_conflict(req.get("winner"))
    else:
        return False, "잘못된 요청"
    if ok:
        try:
            LDY.build()  # 승인 즉시 사실표 · refs 다시 만들기 (공개 저장소 작업 사본 — push는 유경)
            msg += " · 사실표 · refs 갱신"
        except Exception as e:
            msg += f" · 사실표 갱신 실패: {type(e).__name__}"
    return ok, msg


PAGE = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>승인함</title>
<style>
:root{--bg:#f6f5fb;--card:#fff;--ink:#1f2330;--sub:#5d6475;--line:#e4e2ee;
--you:#e9579a;--you-soft:#fde8f1;--ok:#2f9e6e;--ok-soft:#e3f5ec;--hold:#b7791f;--hold-soft:#fbf0dc;
--done:#5867dd;--done-soft:#e8eafc;--gray-soft:#eef0f4}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15161c;--card:#1f2029;--ink:#ecedf3;--sub:#a3a8b8;--line:#33354200;
--you-soft:#3a2030;--ok-soft:#1c3329;--hold-soft:#3a2f1a;--done-soft:#25284a;--gray-soft:#2a2c36}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:Pretendard,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;font-size:15px;line-height:1.55}
.wrap{max-width:1040px;margin:0 auto;padding:20px 16px 60px}
.hero{background:linear-gradient(120deg,#fbe3ef,#e6e8fc 60%,#e2f4ec);border-radius:18px;padding:20px 22px;margin-bottom:16px;color:#1f2330}
.hero h1{margin:0 0 4px;font-size:22px}.hero p{margin:0;color:#4a5060;font-size:14px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:14px 0}
.stat{background:var(--card);border-radius:14px;padding:12px 14px;border:1px solid var(--line);cursor:pointer}
.stat b{display:block;font-size:24px}.stat span{font-size:13px;color:var(--sub)}
.stat.on{outline:2px solid var(--done)}
.bar{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 14px}
.bar select,.bar input{font:inherit;padding:7px 10px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink)}
.bar input{flex:1;min-width:160px}
h2{font-size:17px;margin:22px 0 8px}
.card{background:var(--card);border-radius:14px;border:1px solid var(--line);padding:14px 16px;margin:0 0 10px;border-left:6px solid var(--gray-soft)}
.card.human{border-left-color:var(--you)}.card.auto_approve,.card.human_approved{border-left-color:var(--ok)}
.card.auto_hold,.card.human_held{border-left-color:var(--hold)}.card.applied{border-left-color:var(--done)}.card.not_added{border-left-color:#9aa0ae}
.top{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:12.5px;color:var(--sub)}
.tag{padding:2px 8px;border-radius:999px;background:var(--gray-soft);color:var(--ink);font-size:12px}
.tag.k-새선택지{background:var(--you-soft)}.tag.g-B{background:var(--hold-soft)}
.title{font-weight:700;font-size:15.5px;margin:6px 0 4px;word-break:keep-all;overflow-wrap:anywhere}
.title a{color:inherit;text-decoration:none}.title a:hover{text-decoration:underline}
.sum{margin:0 0 6px}.why{color:var(--sub);font-size:13.5px;margin:0 0 6px}
.reason{font-size:13px;padding:6px 10px;border-radius:10px;background:var(--gray-soft);margin:6px 0}
.card.human .reason{background:var(--you-soft)}.card.auto_hold .reason{background:var(--hold-soft)}
.card.auto_approve .reason{background:var(--ok-soft)}
details{font-size:13px;color:var(--sub)}details div{margin:2px 0}
.btns{display:flex;gap:8px;margin-top:8px;flex-wrap:wrap}
button{font:inherit;font-size:14px;border:0;border-radius:10px;padding:7px 14px;cursor:pointer}
.ap{background:var(--ok);color:#fff}.ho{background:var(--hold-soft);color:var(--ink)}.re{background:var(--gray-soft);color:var(--ink)}
.empty{color:var(--sub);padding:8px 2px}
#toast{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);background:#1f2330;color:#fff;padding:8px 14px;border-radius:10px;opacity:0;transition:.2s}
</style></head><body><div class="wrap">
<div class="hero"><h1>승인함</h1><p>기존 선택지의 갱신·새 근거는 원문 대조 검수를 통과하면 자동 승인된다(B등급 타사 사례·데이터 정책 축은 참고용). 여기서는 <b>유경 확인</b>만 고르면 된다. 자동 판정도 버튼으로 뒤집을 수 있다.</p></div>
<div id="ledger"></div>
<h2 style="margin-top:26px">후보</h2>
<div class="stats" id="stats"></div>
<div class="bar"><select id="fArea"><option value="">모든 영역</option></select>
<select id="fKind"><option value="">모든 종류</option><option>갱신</option><option>새 근거</option><option>새 선택지</option></select>
<input id="fQ" placeholder="제목·요지·선택지 검색"></div>
<div id="list"></div></div><div id="toast"></div>
<script>
const G=[["human","유경 확인","승인하거나 보류할 후보"],["auto_approve","자동 승인 · 반영 대기","\"후보 반영해줘\" 하면 refs에 들어감"],
["auto_hold","자동 보류","원문과 어긋나 막아 둔 후보"],["human_approved","유경 승인","반영 대기"],["human_held","유경 보류",""],
["ingested","원장에 들어감","주장으로 쪼개져 사실표 칸에 들어간 후보"],["applied","반영됨","refs에 들어간 후보"],["not_added","승인했지만 반영 안 됨","선택지당 근거 10건 · 영역당 선택지 6개 상한, 또는 기존 근거와 같은 내용"],["untriaged","미분류","검수·분류 전"]];
let D=[],only="",LG={cells:[],conflicts:[]};
const $=s=>document.querySelector(s);
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function lcard(c){const cl=c.claims.map(x=>`<div style="margin:4px 0">· ${esc(x.statement)} <span style="color:var(--sub)">(${esc(x.effective)} · ${esc(x.grade)} · <a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.source)}</a>)</span><br><span style="color:var(--sub);font-size:12.5px">원문: “${esc(x.quote)}”</span></div>`).join("");
 return `<div class="card human" data-k="${esc(c.key)}"><div class="top"><span class="tag">${esc(c.axis)}</span><span>${esc(c.option)}</span><span>· ${esc(c.name)}</span><span>· ${esc((c.kinds||[]).join(", "))}</span></div>
 <div class="reason"><b>지금</b> ${esc(c.old||"(빈칸)")}</div><div class="reason" style="background:var(--ok-soft)"><b>바뀔 요약</b> ${esc(c.new||"(요약 제안 아직 없음)")}${c.problems&&c.problems.length?"<br>검사 문제: "+esc(c.problems.join(" / ")):""}</div>
 <details open><summary>새로 들어온 주장 ${c.claims.length}건</summary>${cl}</details>
 <div class="btns"><button class="ap" data-lk="cell" data-act="approve" ${!c.new||c.problems.length?"disabled":""}>칸 승인</button><button class="ho" data-lk="cell" data-act="reject">새 주장 반려</button></div></div>`;}
function ccard(c){return `<div class="card auto_hold"><div class="top"><span class="tag">${esc(c.axis)}</span><span>${esc(c.option)}</span><span>· ${esc(c.name)}</span><span>· 충돌</span></div>
 ${c.claims.map(x=>`<div class="reason">${esc(x.statement)} <span style="color:var(--sub)">(${esc(x.effective)} · ${esc(x.grade)} · <a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.source)}</a>)</span><br><span style="font-size:12.5px;color:var(--sub)">원문: “${esc(x.quote)}”</span><div class="btns"><button class="ap" data-lk="conflict" data-w="${esc(x.claim)}">이것을 현재 사실로</button></div></div>`).join("")}</div>`;}
function renderLedger(){$("#ledger").innerHTML=`<h2>바뀐 칸 · ${LG.cells.length}건</h2><div class="empty" style="padding-top:0">승인하면 사실표와 refs가 바로 바뀐다(push는 따로).</div>`+(LG.cells.length?LG.cells.map(lcard).join(""):`<div class="empty">지금은 바뀐 칸이 없다.</div>`)+`<h2>충돌 · ${LG.conflicts.length}건</h2>`+(LG.conflicts.length?LG.conflicts.map(ccard).join(""):`<div class="empty">지금은 충돌이 없다.</div>`);}
async function load(){LG=await (await fetch("/api/ledger")).json();renderLedger();D=(await (await fetch("/api/data")).json()).items;
 const areas=[...new Set(D.map(x=>x.area))].sort();const a=$("#fArea");const v=a.value;
 a.innerHTML='<option value="">모든 영역</option>'+areas.map(x=>`<option>${esc(x)}</option>`).join("");a.value=v;render();}
function card(x){const btn=(x.group==="applied"||x.group==="not_added"||x.group==="ingested")?"":
 (x.group==="human"||x.group==="untriaged"?`<button class="ap" data-a="approve">승인</button><button class="ho" data-a="hold">보류</button>`:
 x.group==="auto_approve"?`<button class="ho" data-a="hold">보류로 바꾸기</button><button class="re" data-a="approve">확정 승인</button>`:
 x.group==="auto_hold"?`<button class="ap" data-a="approve">그래도 승인</button>`:`<button class="re" data-a="reset">되돌리기</button>`);
 return `<div class="card ${x.group}" data-d="${x.date}" data-i="${x.id}">
 <div class="top"><span>${x.date}</span><span class="tag">${esc(x.area)}</span><span class="tag k-${esc((x.kind||"").replace(/ /g,""))}">${esc(x.kind)}</span>
 <span class="tag g-${esc(x.grade)}">${esc(x.grade)}등급</span><span>${esc(x.option||"(새 선택지)")}</span></div>
 <div class="title"><a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.title)}</a></div>
 <p class="sum">${esc(x.summary)}</p><p class="why">왜 후보인가 · ${esc(x.why)}</p>
 <div class="reason">${esc(x.reason)}${x.review_note&&!x.reason.includes(x.review_note)?" · 검수 메모: "+esc(x.review_note):""}</div>
 <details><summary>출처·근거 자세히</summary><div>출처 · ${esc(x.source)} · ${esc(x.date_info)}</div><div>등급 주장 · ${esc(x.grade_claim)}</div>
 <div>평가 축 · ${esc((x.axes||[]).join(" / "))}</div><div>관련 기존 근거 · ${esc(x.related||"없음")}</div><div>id · ${x.id}</div></details>
 <div class="btns">${btn}</div></div>`;}
function render(){const ar=$("#fArea").value,k=$("#fKind").value,q=$("#fQ").value.trim().toLowerCase();
 const f=D.filter(x=>(!ar||x.area===ar)&&(!k||x.kind===k)&&(!q||[x.title,x.summary,x.option].join(" ").toLowerCase().includes(q)));
 $("#stats").innerHTML=G.filter(g=>g[0]!=="untriaged"||f.some(x=>x.group==="untriaged")).map(g=>`<div class="stat ${only===g[0]?"on":""}" data-g="${g[0]}"><b>${f.filter(x=>x.group===g[0]).length}</b><span>${g[1]}</span></div>`).join("");
 $("#list").innerHTML=G.filter(g=>!only||only===g[0]).map(g=>{const xs=f.filter(x=>x.group===g[0]);if(!xs.length&&g[0]!=="human")return"";
  return `<h2>${g[1]} · ${xs.length}건</h2>`+(g[2]?`<div class="empty" style="padding-top:0">${g[2]}</div>`:"")+(xs.length?xs.map(card).join(""):`<div class="empty">지금은 볼 후보가 없다.</div>`);}).join("");}
document.addEventListener("click",async e=>{const lb=e.target.closest("button[data-lk]");if(lb){lb.disabled=true;
 const body=lb.dataset.lk==="cell"?{kind:"cell",key:lb.closest(".card").dataset.k,action:lb.dataset.act}:{kind:"conflict",winner:lb.dataset.w};
 const j=await (await fetch("/api/ledger-decide",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)})).json();
 const t=$("#toast");t.textContent=j.message;t.style.opacity=1;setTimeout(()=>t.style.opacity=0,2200);await load();return;}
 const s=e.target.closest(".stat");if(s){only=only===s.dataset.g?"":s.dataset.g;render();return;}
 const b=e.target.closest("button[data-a]");if(!b)return;const c=b.closest(".card");b.disabled=true;
 const r=await fetch("/api/decide",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({date:c.dataset.d,id:c.dataset.i,action:b.dataset.a})});
 const j=await r.json();const t=$("#toast");t.textContent=j.message;t.style.opacity=1;setTimeout(()=>t.style.opacity=0,1400);await load();});
["#fArea","#fKind"].forEach(s=>$(s).addEventListener("change",render));$("#fQ").addEventListener("input",render);load();
</script></body></html>"""


class H(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        b = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if self.path.startswith("/api/ledger"):
            return self._send(200, json.dumps(ledger_data(), ensure_ascii=False), "application/json")
        if self.path.startswith("/api/data"):
            self._send(200, json.dumps(collect(), ensure_ascii=False), "application/json")
        elif self.path in ("/", "/index.html"):
            self._send(200, PAGE, "text/html")
        else:
            self._send(404, "없음", "text/plain")

    def do_POST(self):
        if self.path not in ("/api/decide", "/api/ledger-decide"):
            return self._send(404, "없음", "text/plain")
        try:
            req = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            ok, msg = (ledger_decide(req) if self.path == "/api/ledger-decide"
                       else decide(req.get("date"), req.get("id"), req.get("action")))
        except Exception as e:
            ok, msg = False, f"오류: {type(e).__name__}"
        self._send(200 if ok else 400, json.dumps({"ok": ok, "message": msg}, ensure_ascii=False), "application/json")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print(f"후보 승인함 — http://127.0.0.1:{PORT}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
