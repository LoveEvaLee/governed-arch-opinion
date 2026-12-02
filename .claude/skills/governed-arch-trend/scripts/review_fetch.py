"""원문 대조 검수용 본문 텍스트를 내려받는다.

자동 승인 후보(triage.precheck를 통과한 것)만 원문을 열어 본문 텍스트를 _data/pages/{날짜}/{id}.txt로 저장한다.
검수 에이전트는 웹을 열지 않고 이 텍스트만 읽는다 — 무인 실행에서 웹 도구 권한이 필요 없게.
pages/는 git에 올리지 않는다(.gitignore). 이미 받은 것은 다시 받지 않는다.

사용법: review_fetch.py [YYYY-MM-DD ...] | --all
출력: 대조가 필요한 후보 수(표준 출력 마지막 줄 'NEED=N')
"""
import datetime as dt
import html
import re
import sys
import urllib.request

from common import DATA, load
from triage import precheck

MAX_CHARS = 60000  # 1.2만 자일 때 긴 블로그 · 릴리스 노트가 잘려 검수가 '불명확'으로 빠졌다(2026-12-02 실측)


def to_text(raw):
    s = re.sub(r"(?is)<(script|style|noscript|svg|nav|footer|header)[^>]*>.*?</\1>", " ", raw)
    s = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h[1-6]>|</tr>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t\r\f\v]+", " ", s)
    s = re.sub(r"\n\s*\n+", "\n", s)
    return s.strip()


def fetch_text(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            if r.status != 200:
                return None
            ctype = (r.headers.get("Content-Type") or "").lower()
            if "html" not in ctype and "text" not in ctype and "xml" not in ctype:
                return None
            raw = r.read(3_000_000).decode(r.headers.get_content_charset() or "utf-8", "ignore")
    except Exception:
        return None
    return to_text(raw)


def main():
    args = sys.argv[1:] or [dt.date.today().isoformat()]
    dates = sorted(p.stem for p in (DATA / "digests").glob("*.json")) if args == ["--all"] else args
    need = got = miss = 0
    for d in dates:
        dg = load(DATA / "digests" / f"{d}.json") or {}
        for c in dg.get("candidates", []):
            if precheck(c):
                continue
            need += 1
            out = DATA / "pages" / d / f"{c['id']}.txt"
            if out.exists():
                got += 1
                continue
            t = fetch_text(c["url"])
            if not t:
                miss += 1
                continue
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(f"URL: {c['url']}\n\n{t[:MAX_CHARS]}\n", encoding="utf-8")
            got += 1
    print(f"[review_fetch] {len(dates)}일 — 대조 대상 {need} · 본문 확보 {got} · 못 받음 {miss}")
    print(f"NEED={need}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
