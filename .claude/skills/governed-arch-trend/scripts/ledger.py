"""근거 원장과 사실표 — 스키마 · 규칙 엔진 (docs/근거원장_설계.md 4~6절).

판정은 이 파일의 코드가 한다. AI는 주장을 뽑고 칸 · 사실 키 · 정규화 값을 제안할 뿐이다.
이 모듈은 파일을 읽고 쓰는 일과 판정을 분리한다 — 판정 함수(decide, ceiling, check_*)는
순수 함수라 단위 시험(tests/test_ledger.py)으로 고정한다.

원장 파일 (비공개 상태 리포 _data/ledger/)
  sources.jsonl  출처 1건 = 1줄
  claims.jsonl   주장 1건 = 1줄. 덧붙이기만 한다 — 같은 claim id의 마지막 줄이 현재 상태
"""
import datetime as dt
import json
import re
import unicodedata

# ── 칸: 보는 항목 32개 (rubric/평가축.md의 id와 같아야 한다) ─────────────────────────
ITEMS = {
    "cost.initial": ("비용", "초기 비용"), "cost.license": ("비용", "라이선스 · 구독"),
    "cost.infra": ("비용", "인프라 사용료"), "cost.staff": ("비용", "운영 인력"), "cost.exit": ("비용", "전환 비용"),
    "eff.func": ("효과", "기능 요구"), "eff.nonfunc": ("효과", "비기능 요구"), "eff.migrate": ("효과", "이관 요구"),
    "ops.components": ("효율", "관리할 구성요소"), "ops.mode": ("효율", "운영 방식"),
    "ops.integration": ("효율", "운영 체계 연결"), "ops.maintenance": ("효율", "유지보수 부담"), "ops.skills": ("효율", "새 기술"),
    "trend.maturity": ("동향 적합성", "성숙도"), "trend.community": ("동향 적합성", "커뮤니티 · 생태계"),
    "trend.lockin": ("동향 적합성", "종속성"), "trend.direction": ("동향 적합성", "방향"),
    "cust.account": ("커스터마이징", "계정 · OU 배치"), "cust.network": ("커스터마이징", "네트워크"),
    "cust.identity": ("커스터마이징", "ID · 권한"), "cust.guardrail": ("커스터마이징", "가드레일"),
    "cust.tagging": ("커스터마이징", "태깅 · 로깅"),
    "dp.classify": ("데이터 정책", "분류"), "dp.access": ("데이터 정책", "접근"), "dp.egress": ("데이터 정책", "반출"),
    "dp.retention": ("데이터 정책", "보존"), "dp.lineage": ("데이터 정책", "리니지"),
    "ai.data": ("AI 인프라 적합성", "데이터 제공 경로"), "ai.metadata": ("AI 인프라 적합성", "메타데이터 노출"),
    "ai.authz": ("AI 인프라 적합성", "권한 전파"), "ai.exec": ("AI 인프라 적합성", "실행 연계"),
    "ai.protocol": ("AI 인프라 적합성", "연계 방식"),
}
GRADES = "ABCD"
STATUSES = ("current", "superseded", "conflict", "rejected", "expired", "unmapped")
CONFLICT_WINDOW_DAYS = 30  # 같은 날짜대로 보는 폭 — 이 안에서 같은 등급이 다른 말을 하면 충돌
STALE_MONTHS = {"AI플랫폼": 12}  # 「오래됨」 기준 — 나머지 영역은 24개월(① 동향수집 「날짜 기준」)
DEFAULT_STALE_MONTHS = 24
FACT_KEY = re.compile(r"^[a-z0-9]+(?:[-.][a-z0-9]+)*$")
QUOTE_MAX = 200


class SchemaError(ValueError):
    pass


# ── 스키마 검사 ──────────────────────────────────────────────────────────────────
def validate_source(s):
    for k in ("src", "url", "title", "grade", "checked"):
        if not s.get(k):
            raise SchemaError(f"출처 {s.get('src')}: {k} 없음")
    if s["grade"] not in GRADES:
        raise SchemaError(f"출처 {s['src']}: 등급 {s['grade']}")
    if not str(s["url"]).startswith(("http://", "https://")):
        raise SchemaError(f"출처 {s['src']}: URL 형식")
    return s


def validate_claim(c, options=None):
    for k in ("claim", "src", "area", "option", "item", "fact_key", "statement", "quote", "grade", "status"):
        if c.get(k) in (None, ""):
            raise SchemaError(f"주장 {c.get('claim')}: {k} 없음")
    if c["item"] not in ITEMS and c["status"] != "unmapped":
        raise SchemaError(f"주장 {c['claim']}: 보는 항목 {c['item']} 없음")
    if not FACT_KEY.match(c["fact_key"]):
        raise SchemaError(f"주장 {c['claim']}: 사실 키 형식 {c['fact_key']} (소문자 · 숫자 · '-' · '.')")
    if c["grade"] not in GRADES:
        raise SchemaError(f"주장 {c['claim']}: 등급 {c['grade']}")
    if c["status"] not in STATUSES:
        raise SchemaError(f"주장 {c['claim']}: 상태 {c['status']}")
    if len(c["quote"]) > QUOTE_MAX:
        raise SchemaError(f"주장 {c['claim']}: 인용 {len(c['quote'])}자 > {QUOTE_MAX}")
    if options is not None and c["option"] not in options and c["status"] != "unmapped":
        raise SchemaError(f"주장 {c['claim']}: 감시 선택지 아님 {c['option']}")
    return c


# ── 원문 인용 실재 검사 — 요약이 원문을 넘어서는 것을 구조로 막는다 ─────────────────────
def _norm(t):
    t = unicodedata.normalize("NFKC", t or "")
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", t).strip().lower()


def quote_found(quote, source_text):
    """인용문이 원문 텍스트에 그대로 있는가 (공백 · 대소문자 · 따옴표 모양만 무시)."""
    q = _norm(quote)
    return bool(q) and q in _norm(source_text)


# ── 날짜 · 등급 ─────────────────────────────────────────────────────────────────
def _date(s):
    return dt.date.fromisoformat(str(s)[:10]) if s else None


def grade_rank(g):
    return GRADES.index(g)  # 작을수록 높다 — A=0


def effective_grade(c):
    """참고용은 판정 상한 계산에서 B 이하로 본다(설계 4절)."""
    g = c.get("claim_grade") or c["grade"]
    if c.get("reference") and grade_rank(g) < grade_rank("B"):
        return "B"
    return g


EVENT_LAST = {"ga", "launch", "first-version", "first-release", "origin", "foundation", "rename", "post-maintenance"}


def fact_type(c):
    """사건 사실(event): '언제 무엇이 일어났다' — GA 시점 · 출시 · 재단 소속 · 개명. 시간이 지나도 틀리지 않는다.
    상태 사실(state): '지금 이렇다' — 버전 · 가격 · 릴리스 주기 · 커뮤니티 규모. 만료 대상(2026-12-02 유경 결정)."""
    if c.get("fact_type") in ("event", "state"):
        return c["fact_type"]
    last = c.get("fact_key", "").split(".")[-1]  # 사실 키의 마지막 마디로만 본다 — 'ga-region-count'(바뀌는 값)를 사건으로 잡지 않게
    return "event" if last in EVENT_LAST or last.endswith("-ga") else "state"


def is_expired(c, today, area=None):
    if fact_type(c) == "event":
        return False
    pub = _date(c.get("published") or c.get("effective"))
    if pub is None:
        return False
    months = STALE_MONTHS.get(area or c.get("area"), DEFAULT_STALE_MONTHS)
    limit = dt.date(today.year - (months // 12), today.month, min(today.day, 28))
    return pub < limit


# ── 규칙 엔진 (설계 5절) ─────────────────────────────────────────────────────────
def same_value(a, b):
    if a is None or b is None:
        return False
    if isinstance(a, list) and isinstance(b, list):
        return sorted(map(str, a)) == sorted(map(str, b))
    return _norm(str(a)) == _norm(str(b))


def decide(new, current, options):
    """새 주장 하나를 같은 칸 · 같은 사실 키의 현재 주장들(current)과 비교해 처리를 정한다.

    반환: {"outcome": 이름, "new_status": 새 주장의 상태, "supersede": [대체할 claim id],
          "conflict_with": [claim id], "human": 사람 승인이 필요한가}
    outcome: new_option · unmapped · add · confirm · update · weak_update · conflict · stale_arrival
    """
    if new["option"] not in options:
        return {"outcome": "new_option", "new_status": "unmapped", "supersede": [], "conflict_with": [], "human": True}
    if new["item"] not in ITEMS:
        return {"outcome": "unmapped", "new_status": "unmapped", "supersede": [], "conflict_with": [], "human": True}
    same_key = [c for c in current if c["option"] == new["option"] and c["item"] == new["item"]
                and c["fact_key"] == new["fact_key"] and c["status"] in ("current", "conflict")]
    if not same_key:
        return {"outcome": "add", "new_status": "current", "supersede": [], "conflict_with": [], "human": True}
    if new.get("src_url") and any(c.get("src_url") == new["src_url"] for c in same_key):
        # 같은 원문을 다시 넣은 것 — 새 사실이 아니라 확인(2026-12-02 하루 실행 시험에서 발견)
        if new.get("value") is None or all(same_value(new.get("value"), c.get("value")) for c in same_key):
            return {"outcome": "confirm", "new_status": "current", "supersede": [], "conflict_with": [], "human": False}
    if new.get("value") is None:  # 서술형은 대체하지 못하고 나란히 추가만 된다
        return {"outcome": "add", "new_status": "current", "supersede": [], "conflict_with": [], "human": True}
    if all(same_value(new.get("value"), c.get("value")) for c in same_key):
        return {"outcome": "confirm", "new_status": "current", "supersede": [], "conflict_with": [], "human": False}
    differ = [c for c in same_key if not same_value(new.get("value"), c.get("value"))]
    nd, ng = _date(new.get("effective")), grade_rank(effective_grade(new))
    newer_all, close, weaker = True, [], []
    for c in differ:
        cd, cg = _date(c.get("effective")), grade_rank(effective_grade(c))
        if nd is None or cd is None:
            close.append(c["claim"]); continue
        gap = (nd - cd).days
        same_pub = bool(new.get("publisher")) and new.get("publisher") == c.get("publisher")
        if gap == 0 or (abs(gap) <= CONFLICT_WINDOW_DAYS and ng == cg and not same_pub):
            # 같은 날 다른 값, 또는 다른 발행처가 같은 시기에 다른 말 — 충돌.
            # 같은 발행처가 시간 순서대로 낸 것(릴리스 1.2.15 → 1.2.20)은 갱신이다(2026-12-02 시범에서 발견)
            close.append(c["claim"])
        elif gap < 0:
            newer_all = False
        elif ng > cg:
            weaker.append(c["claim"])
    if close:
        return {"outcome": "conflict", "new_status": "conflict", "supersede": [], "conflict_with": close, "human": True}
    if not newer_all:  # 이미 더 새 주장이 있다 — 과거 사실로 이력에만 남긴다
        return {"outcome": "stale_arrival", "new_status": "superseded", "supersede": [], "conflict_with": [], "human": False}
    if weaker:
        return {"outcome": "weak_update", "new_status": "conflict", "supersede": [], "conflict_with": weaker, "human": True}
    return {"outcome": "update", "new_status": "current", "supersede": [c["claim"] for c in differ],
            "conflict_with": [], "human": True}


# ── 칸 (설계 6절) ───────────────────────────────────────────────────────────────
def ceiling(claims):
    """rubric 「근거 등급과 판정의 상한」 — 칸의 current 주장 중 가장 좋은 등급으로."""
    cur = [c for c in claims if c["status"] == "current"]
    if not cur:
        return "〔미정〕"
    best = min(grade_rank(effective_grade(c)) for c in cur)
    return {0: "상 · 중 · 하", 1: "상 · 중 · 하", 2: "중 · 하"}.get(best, "〔미정〕")


SENT = re.compile(r"(?<=다\.|\]\.)\s+")  # 문장 끝: '…다.' 또는 '…[c-…].' (모델 ID 'global.' 같은 점에서 끊지 않게)
CITE = re.compile(r"\[c-[0-9a-z\-]+\]")
UNCITED_OK = re.compile(r"(없다|없음|찾지 못했다|찾지 못함|아니다)\.?$")  # 인용 없이 써도 되는 것: 부재 · 부정 메모
NUM = re.compile(r"\d{4}-\d{2}-\d{2}|\$?\d[\d,]*(?:\.\d+)?%?")


def check_summary(summary, cell_claims):
    """칸 요약 검사. 문제 목록을 돌려준다(빈 목록이면 통과).
    인용한 claim id가 칸의 current에 있는가, 요약의 숫자 · 날짜가 인용한 주장에 있는가."""
    problems = []
    cur = {c["claim"]: c for c in cell_claims if c["status"] == "current"}
    cited = re.findall(r"\[(c-[0-9a-z\-]+)\]", summary)
    if not cited and cur:
        problems.append("인용 없음")
    for cid in cited:
        if cid not in cur:
            problems.append(f"칸의 현재 주장이 아님: {cid}")
    pool = " ".join(f"{cur[c]['statement']} {json.dumps(cur[c].get('value'), ensure_ascii=False)} {cur[c].get('effective', '')}"
                    for c in cited if c in cur)
    pool_n = _norm(pool).replace(",", "")
    for sent in SENT.split(summary.strip()):
        sent = sent.strip()
        if sent and not CITE.search(sent) and not (sent.startswith("이전에는") or UNCITED_OK.search(sent) or "충돌" in sent):
            problems.append(f"인용 없는 문장(이력 · 부재 메모만 허용): {sent[:60]}")
    for tok in NUM.findall(re.sub(r"\[c-[^\]]+\]", "", summary)):
        t = tok.replace(",", "").lower()
        if t.isdigit() and len(t) == 1:
            continue  # 한 자리 숫자(개수 표현)는 검사하지 않는다
        if t not in pool_n:
            problems.append(f"인용한 주장에 없는 숫자 · 날짜: {tok}")
    return problems


def build_cell(option, item, claims, today=None, last_changed=None):
    cell = [c for c in claims if c["option"] == option and c["item"] == item]
    cur = [c for c in cell if c["status"] == "current"]
    cur.sort(key=lambda c: (grade_rank(effective_grade(c)), -(_date(c.get("effective")) or dt.date.min).toordinal()))
    return {
        "option": option, "item": item, "axis": ITEMS[item][0], "name": ITEMS[item][1],
        "current": [c["claim"] for c in cur],
        "conflicts": [c["claim"] for c in cell if c["status"] == "conflict"],
        "sources": len({c["src"] for c in cur}),
        "best_grade": effective_grade(cur[0]) if cur else None,
        "ceiling": ceiling(cell), "last_changed": last_changed,
        "representative": [c["src"] for c in cur[:2]],
    }


# ── 원장 입출력 (덧붙이기 전용) ──────────────────────────────────────────────────
def read_jsonl(path):
    out = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    out.append(json.loads(line))
    except FileNotFoundError:
        pass
    return out


def latest(rows, key):
    """같은 id의 마지막 줄이 현재 상태."""
    d = {}
    for r in rows:
        d[r[key]] = r
    return list(d.values())


def append_jsonl(path, rows):
    with open(path, "a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def apply(new, current, options, today=None):
    """판정 결과를 원장에 덧붙일 줄 목록으로 바꾼다(파일은 쓰지 않는다)."""
    today = today or dt.date.today()
    r = decide(new, current, options)
    rows = [dict(new, status=r["new_status"], conflict_with=r["conflict_with"],
                 decided_by="rule", added=str(today))]
    by_id = {c["claim"]: c for c in current}
    for cid in r["supersede"]:
        rows.append(dict(by_id[cid], status="superseded", superseded_by=new["claim"], decided_by="rule", added=str(today)))
    for cid in r["conflict_with"]:
        if by_id[cid]["status"] != "conflict":
            rows.append(dict(by_id[cid], status="conflict",
                             conflict_with=sorted(set(by_id[cid].get("conflict_with", [])) | {new["claim"]}),
                             decided_by="rule", added=str(today)))
    return r, rows
