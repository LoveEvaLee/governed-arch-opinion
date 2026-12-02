"""사실표(facts/{영역}.json) → refs/{영역}.md 렌더 (docs/근거원장_설계.md 7절).

refs는 이 스크립트의 결과물이다. 사람이 refs를 직접 고치지 않는다 — 고칠 것은 원장 · 사실표다.
사용법: render_refs.py [영역 ...]   (기본: facts/에 있는 영역 전부)
"""
import json
import os
import pathlib
import re
import sys

from common import REPO
from ledger import ITEMS

FACTS = pathlib.Path(os.environ.get("GAT_FACTS_DIR", REPO / "facts"))
OUT = pathlib.Path(os.environ.get("GAT_REFS_OUT", REPO / "refs"))  # 초안 렌더는 다른 폴더로
BANNER = ("> 이 파일은 `facts/{area}.json`(사실표)에서 자동으로 만든다. 직접 고치지 않는다 — "
          "고칠 것은 원장(비공개)과 사실표다. 설계: `docs/근거원장_설계.md`.")


def esc(t):
    return str(t or "").replace("|", "\\|").replace("\n", " ")


def render(area):
    f = json.load(open(FACTS / f"{area}.json", encoding="utf-8"))
    src = f["sources"]
    L = [f"# 참조 — {area}", "", BANNER.format(area=area), "",
         f"사실표 갱신: {f['updated']} · 출처 {len(src)}개 · 현재 주장 {f['counts']['current']}건 · "
         f"이력(대체됨) {f['counts']['superseded']}건 · 충돌 {f['counts']['conflict']}건", "",
         "**읽는 법.** 칸 = 선택지 × 평가 축의 보는 항목(`rubric/평가축.md`). 요약의 [c-…]는 주장 id이고, "
         "주장 · 원문 인용 · 출처는 사실표에서 찾는다. 판정(상 · 중 · 하)은 없다 — ③④⑤가 이 칸으로 판정한다. "
         "「판정 상한」은 칸의 가장 좋은 근거 등급으로 코드가 계산한 값이다(`rubric/평가축.md` 「근거 등급과 판정의 상한」). "
         "〔미정〕 칸은 공개 자료에서 근거를 찾지 못한 칸이다.", "",
         "## 선택지 요약", "",
         "| 선택지 | 채운 칸 | 〔미정〕 칸 | 충돌 | 출처 수 | 최근 변경 |", "|---|---|---|---|---|---|"]
    for o in f["options"]:
        cells = [c for c in f["cells"] if c["option"] == o["name"]]
        filled = sum(1 for c in cells if c["current"])
        conf = sum(1 for c in cells if c["conflicts"])
        srcs = len({s for c in cells for s in c.get("all_sources", [])})
        last = max((c.get("last_changed") or "" for c in cells), default="")
        L.append(f"| {esc(o['name'])} | {filled} / {len(cells)} | {len(cells) - filled} | {conf} | {srcs} | {last} |")
    for o in f["options"]:
        L += ["", "---", "", f"## {o['name']}", ""]
        if o.get("intro"):
            L += [o["intro"], ""]
        L += ["| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |", "|---|---|---|---|---|---|"]
        for c in [c for c in f["cells"] if c["option"] == o["name"]]:
            axis, name = ITEMS[c["item"]]
            if c["current"]:
                rep = " · ".join(f"[{esc(src[s]['title'])}]({src[s]['url']}) ({src[s]['grade']})" for s in c["representative"][:1])
                cited = len(set(re.findall(r"\[(c-[0-9a-z\-]+)\]", c["summary"])) & set(c["current"]))
                more = f" (주장 {len(c['current'])}건 중 요약 인용 {cited}건)" if cited < len(c["current"]) else ""
                L.append(f"| {axis} | {name} | {esc(c['summary'])}{more} | {rep} | {c['sources']} · {c.get('last_changed') or ''} | {c['ceiling']} |")
            else:
                L.append(f"| {axis} | {name} | 〔미정〕 — {esc(c.get('empty_reason') or '공개 자료에서 근거를 찾지 못함')} | — | 0 | 〔미정〕 |")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{area}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return len(L)


if __name__ == "__main__":
    areas = sys.argv[1:] or sorted(p.stem for p in FACTS.glob("*.json"))
    for a in areas:
        print(f"[render_refs] refs/{a}.md — {render(a)}줄")
