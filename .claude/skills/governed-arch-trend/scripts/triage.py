"""후보를 「자동 승인 · 유경 확인 · 자동 보류」로 나누고 큐 노트 체크 줄에 결과를 적는다.

판정은 코드가 한다. 검수 에이전트(review)는 원문 대조 결과만 내고, 이 파일의 규칙이 그 결과와
digest 필드를 보고 상태를 정한다. 유경이 승인 화면에서 이미 결정한 후보는 건드리지 않는다.

규칙 (2026-12-02 유경 결정, 같은 날 2차 — 데이터 정책 축·B등급 타사 사례는 참고용으로 자동 승인)
  유경 확인  새 선택지 · 선택지 없음 · C 이하 등급 · 원문이 PDF · URL 실패 · 검수 결과 없음/불명확
  자동 보류  검수에서 원문과 어긋남(fail)
  자동 승인  기존 선택지의 갱신/새 근거 · 검수 통과(pass). A등급이 아니거나(B — 타사 사례)
             데이터 정책 축이 걸리면 '참고용'으로 표시한다 — 근거로는 넣되 데이터 정책 축 판정은 유경(CLAUDE.md 6번)

사용법: triage.py [YYYY-MM-DD ...] | --all
"""
import datetime as dt
import json
import re
import sys

from common import DATA, QUEUE, load, save

DECISIONS = DATA / "decisions.jsonl"  # 유경의 결정 기록(승인 화면이 씀) — 이 스크립트는 읽기만 한다


def precheck(c):
    """검수 전에 코드만으로 정해지는 '유경 확인' 사유. 없으면 None(원문 대조 대상)."""
    if not c.get("url_ok", True):
        return "URL 확인 실패"
    if c.get("kind") == "새 선택지" or not c.get("option"):
        return "새 선택지 — 자료집에 선택지를 늘리는 결정"
    if c.get("grade") not in ("A", "B"):
        return f"{c.get('grade')}등급 출처"
    if c["url"].split("?")[0].lower().endswith(".pdf"):
        return "원문이 PDF — 자동 대조 안 함"
    return None


def reference_note(c):
    """자동 승인하되 '참고용'으로 표시할 사유. 없으면 None."""
    notes = []
    if c.get("grade") == "B":
        notes.append("B등급 타사 사례")
    if any("데이터 정책" in a for a in c.get("axes", [])):
        notes.append("데이터 정책 축 — 판정은 유경")
    return " · ".join(notes) or None


def human_decided():
    out = {}
    if DECISIONS.exists():
        for line in DECISIONS.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                out[r["id"]] = r["action"]
    return {k: v for k, v in out.items() if v != "reset"}  # 되돌리기는 자동 분류로 복귀


LINE = re.compile(r"^- \[[ x\-]\] (반영|보류) · id `([0-9a-f]+)`.*$", re.M)


def mark_line(status, cid, reason):
    if status == "auto_approve":
        return f"- [x] 반영 · id `{cid}` · 자동 승인 — {reason}"
    if status == "auto_hold":
        return f"- [-] 보류 · id `{cid}` · 자동 보류 — {reason}"
    return f"- [ ] 반영 · id `{cid}` · 유경 확인 — {reason}"


def triage_date(date, decided):
    dg = load(DATA / "digests" / f"{date}.json")
    if dg is None:
        return None
    rv = {r["id"]: r for r in (load(DATA / "review" / f"{date}.json", {}) or {}).get("reviews", [])}
    rows = []
    for c in dg.get("candidates", []):
        pre = precheck(c)
        r = rv.get(c["id"])
        if pre:
            status, reason = "human", pre
        elif r is None:
            status, reason = "human", "원문 대조 검수 결과 없음"
        elif r.get("verdict") == "pass":
            ref = reference_note(c)
            status = "auto_approve"
            reason = f"참고용({ref}), 원문 대조 통과" if ref else "A등급 공식 발표, 원문 대조 통과"
        elif r.get("verdict") == "fail":
            status, reason = "auto_hold", f"원문과 어긋남: {r.get('note', '')}".strip()
        else:
            status, reason = "human", f"원문 대조 불명확: {r.get('note', '')}".strip()
        rows.append({"id": c["id"], "status": status, "reason": reason,
                     "review": r, "human": decided.get(c["id"])})
    save(DATA / "triage" / f"{date}.json", {"date": date, "rules": "2026-12-02", "items": rows})

    qp = QUEUE / f"{date}.md"
    if qp.exists():
        by_id = {r["id"]: r for r in rows}
        text = qp.read_text(encoding="utf-8")

        def repl(m):
            r = by_id.get(m.group(2))
            if r is None or r["human"]:  # 유경이 결정한 줄은 그대로
                return m.group(0)
            return mark_line(r["status"], r["id"], r["reason"].replace("\n", " ")[:120])

        new = LINE.sub(repl, text)
        if new != text:
            qp.write_text(new, encoding="utf-8")
    return rows


def main():
    args = sys.argv[1:] or [dt.date.today().isoformat()]
    dates = sorted(p.stem for p in (DATA / "digests").glob("*.json")) if args == ["--all"] else args
    decided = human_decided()
    tot = {"auto_approve": 0, "human": 0, "auto_hold": 0}
    for d in dates:
        rows = triage_date(d, decided) or []
        for r in rows:
            tot[r["status"]] += 1
    print(f"[triage] {len(dates)}일 — 자동 승인 {tot['auto_approve']} · 유경 확인 {tot['human']} · 자동 보류 {tot['auto_hold']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
