---
name: governed-arch-trend
description: ① 동향수집의 정기 실행 — 수집이 끝난 영역(refs)의 선택지 변화(GA · EOL · 가격 · 신기능)와 새 선택지 후보를 매일 공개 피드에서 모아, 판정 없이 후보 큐에 쌓고 주 1회 요약 메일을 보낸다. refs는 직접 고치지 않는다 — 유경이 큐에서 고른 후보만 ① 동향수집 지침으로 반영한다. "후보 큐 보여줘", "이번 주 후보", "후보 반영해줘", "감시 소스 추가", "데일리 동향 점검" 요청 시 사용.
---

# governed-arch-trend — 동향 정기 감시

① 동향수집을 매일 무인으로 돌리는 확장이다. 이름의 governed는 **사람이 검수한 것만 refs에 들어간다**는 뜻이다.

## 하는 일과 하지 않는 일

| 한다 | 하지 않는다 |
|---|---|
| 수집이 끝난 영역의 선택지 변화와 새 선택지 후보를 걸러 후보 큐에 쌓는다 | refs · 비교표를 직접 고치기 |
| 후보마다 출처 · 날짜 · 주장 단위 등급 · 걸리는 평가 축을 붙인다 | 판정(상 · 중 · 하) 내기 |
| URL이 실제로 열리는지 확인한다 | 열리지 않는 URL을 후보로 올리기 |
| 후보가 PDF거나 본문에 백서 · 보고서 PDF가 걸려 있으면 `files/`로 내려받아 노트에 경로를 적는다 | JS 렌더링 자료실 긁기, 25MB 초과 파일 받기 |
| 자료가 있는 후보를 Zotero **그룹 라이브러리**(`governed-arch*`)에 서지로 등록한다 — 지식스토어(Zotero MCP) 조회용 | 개인 라이브러리(논문 — 헤르메스)에 넣기, 파일 업로드(스토리지 사용) |
| 주 1회 요약 메일을 개인 메일로 보낸다 | 회사 정보 · `private/` 읽기 |

## 구성

| 위치 | 내용 | 공개 |
|---|---|---|
| `.claude/skills/governed-arch-trend/` | 이 지침, `config/`(소스 · 별칭), `scripts/` | 공개 저장소 |
| `refs/*.md` | 감시 대상의 원천 — 「선택지 요약」 표가 있는 영역만 감시 | 공개 저장소 |
| 상태 폴더 `GAT_STATE`(기본 `~/한양대학교/governed-arch-trend`) | `_data/`(수집 · 매칭 · 큐레이션 · seen · files_ledger), `queue/{날짜}.md`, `files/{날짜}/`(내려받은 PDF) | 비공개 리포 `LoveEvaLee/harness-governed-arch-trend` |

VM은 공개 저장소를 읽기만 한다. 그래서 refs의 감시 대상은 유경이 검수해 push한 것만 VM에 닿는다.

## 흐름 (`scripts/run_daily.sh`)

1. `build_watch.py` — refs 「선택지 요약」에서 선택지를 뽑고 `config/aliases.json` 별칭을 붙여 `_data/watch.json`
2. `collect.py` — `config/sources.json`의 피드 · GitHub 릴리스 · 자료 페이지(`doc_pages`, 정적 HTML의 PDF 링크) 수집 → `_data/collected/{날짜}.json` (seen으로 중복 제거)
3. `match.py` — 선택지 별칭 매칭(「선택지」 풀)과 영역 키워드 매칭(「영역 키워드」 풀, 영역당 15건까지) → `_data/matched/{날짜}.json`
4. 큐레이션(headless Claude, 아래 규칙) → `_data/digests/{날짜}.json`
5. `render_queue.py` — URL 확인 후 `queue/{날짜}.md`. 이때 후보가 PDF거나 본문에 백서류 PDF 링크(whitepaper · report · guide · 백서 · 보고서 등)가 있으면 `files/{날짜}/`로 내려받고(후보당 2개 · 하루 5개 · 파일당 25MB 상한, `_data/files_ledger.json`으로 중복 차단) 노트의 「자료(내려받음)」 행에 링크를 적는다 — 다운로드 실패는 큐 노트 생성을 막지 않는다
5.5. 원문 대조 검수와 분류 — `review_fetch.py`가 자동 승인 후보의 원문 본문을 `_data/pages/`(git 제외)로 받고, `review.sh`(headless Claude, 큐레이터와 다른 호출)가 「원문 대조 검수 규칙」대로 `_data/review/{날짜}.json`을 쓰고, `triage.py`가 「자동 승인 규칙」대로 `_data/triage/{날짜}.json`과 큐 노트 체크 줄을 고친다. 검수가 실패하면 그날 후보는 전부 유경 확인
6. `register_zotero.py` — 자료가 있는 후보(최근 14일 미등록분 소급)를 Zotero 그룹 라이브러리에 report 서지로 등록(태그 `gat/{영역}` · `gat/daily/{날짜}`, extra에 등급·로컬 경로, 장부 `_data/zotero_registered.json`). 그룹(`governed-arch*`)이 없으면 **개인 라이브러리에 넣지 않고 보류** — 논문 라이브러리 오염 방지. 키는 ZOTERO_API_KEY(VM `.harness-env`) → 맥 키체인 `zotero-api`
7. 월요일에는 `weekly_mail.py` — 지난 7일 요약을 개인 메일로

## 큐레이션 규칙 (4단계 — headless Claude가 따른다)

**입력.** `_data/matched/{날짜}.json`의 `items[]`, 그리고 항목의 `area_file`(refs 파일 — 사실표 렌더본). 칸의 현재 사실은 `facts/<영역>.json`에서 본다. refs · facts는 읽기만 한다.

**버린다.** 감시 선택지 · 영역과 실제로 관계없는 것(별칭이 우연히 걸린 것), 이미 refs에 같은 내용이 있는 것, 홍보 · 채용 글, B 출처(기업 기술 블로그)의 도입 · 운영 사례가 아닌 글. 대부분 버려지는 것이 정상이다.

**남긴 항목마다 `kind`를 하나 고른다.**

| kind | 언제 |
|---|---|
| 갱신 | 사실표 칸의 현재 사실이 바뀌었다 — GA · 지원 종료 · 가격 · 한도 · 버전 정책. `related_evidence`에 바뀌는 칸을 적는다(예: "AWS Glue · trend.maturity") |
| 새 근거 | 그 선택지의 「비어 있는 것」에 적힌 축 · 보는 항목을 채운다 |
| 새 선택지 | 이 영역에 refs에 없는 선택지 후보가 나왔다(「영역 키워드」 풀에서 주로 나온다) |

**등급은 ① 동향수집 SKILL.md와 같다 — 주장 단위.** 출처 등급(`source_grade`)을 출발점으로 하되, 벤더가 자기 제품이 낫다고 하는 비교 주장은 D. D가 되는 후보는 올리지 않는다. 애매하면 낮은 쪽.

**날짜.** 피드의 `published`를 쓴다. 없으면 "날짜 없음"이라 적고, 공식 문서 · 릴리스 노트면 「상시 갱신 — 확인 {날짜} 기준」, 블로그 · 사례면 D로 보고 올리지 않는다. 발행이 기준(AI · 에이전트 플랫폼 12개월, 나머지 24개월)보다 오래되면 「오래됨」.

**쓰지 않는다.** 피드 요약에 없는 내용을 추론해서 채우지 않는다 — 모르는 칸은 〔미정〕. 원문을 길게 옮기지 않고 요지만 한국어로 쓴다.

**출력 스키마** — `_data/digests/{날짜}.json`

```json
{
  "date": "YYYY-MM-DD",
  "collected": 0, "pooled": 0, "dropped": 0,
  "candidates": [
    {
      "id": "항목 id 그대로", "area": "ETL오케스트레이션",
      "kind": "갱신 | 새 근거 | 새 선택지",
      "option": "refs의 선택지 이름 그대로 (새 선택지면 null)",
      "title_ko": "한 줄 제목", "url": "항목 url 그대로", "source_name": "소스 이름 그대로",
      "date_info": "발행 YYYY-MM-DD · 확인 YYYY-MM-DD · 오래됨 아님",
      "grade": "A | B | C", "grade_claim": "이 등급으로 받치는 주장 한 줄",
      "summary_ko": "요지 한두 문장", "axes": ["축 — 보는 항목"],
      "related_evidence": "칸 참조(선택지 · 보는 항목 id) 또는 null",
      "why_ko": "왜 후보인가 — 무엇이 바뀌었나 / 어느 빈칸을 채우나 / 어떤 새 선택지인가"
    }
  ]
}
```

후보가 없어도 `candidates: []`로 파일을 쓴다. 영역마다 하루 10건을 넘기지 않는다.

## 원문 대조 검수 규칙 (검수 단계 — headless Claude가 따른다)

큐레이터와 다른 호출이 맡는다. 후보를 만든 쪽이 스스로 검수하면 자기 편을 들기 때문이다. 검수는 **판정하지 않는다** — 원문과 맞는지만 보고, 상태(자동 승인 · 유경 확인 · 자동 보류)는 `triage.py`의 코드 규칙이 정한다.

**입력.** `_data/digests/{날짜}.json`의 후보 가운데 `_data/pages/{날짜}/{id}.txt`(원문 본문 텍스트)가 있는 것만. `related_evidence`가 있으면 `facts/<영역>.json`의 그 칸(현재 주장)을 읽는다. 웹은 열지 않는다.

**후보마다 네 가지를 본다.**

| 검사 | 통과 조건 |
|---|---|
| summary | `summary_ko`의 사실(기능 · 수치 · 상태)이 원문 텍스트에 있다. 원문에 없는 내용이 하나라도 있으면 실패 |
| date | `date_info`의 발행일이 원문의 날짜와 맞다. 원문에 날짜가 없으면 null |
| claim | `grade_claim`이 원문 문장으로 받쳐진다. 벤더가 자기 제품이 낫다고 하는 비교 주장이면 실패 |
| evidence | `related_evidence`가 가리키는 칸과 실제로 같은 주제다(갱신이면 그 칸의 현재 사실이 바뀐다). 없으면 null |

**verdict.** 네 검사에 false가 하나라도 있으면 `fail`. 원문 텍스트가 짧거나 깨져(로그인 · 오류 페이지, 본문 없음) 확인할 수 없으면 `unclear`. 나머지는 `pass`. 애매하면 `unclear` — 자동 승인보다 유경 확인 쪽으로 기운다.

**출력** — `_data/review/{날짜}.json`

```json
{"date": "YYYY-MM-DD", "reviews": [
  {"id": "후보 id", "verdict": "pass | fail | unclear",
   "checks": {"summary": true, "date": true, "claim": true, "evidence": null},
   "note": "fail · unclear일 때 무엇이 어긋났는지 한 줄(원문 표현 인용 포함), pass면 빈 문자열"}
]}
```

## 자동 승인 규칙 (`triage.py` — 2026-12-02 유경 결정, 같은 날 2차 확대)

| 상태 | 조건 | 큐 노트 체크 줄 |
|---|---|---|
| 유경 확인 | 새 선택지 · 선택지 없음 · C 이하 등급 · 원문 PDF · URL 실패 · 검수 결과 없음 또는 `unclear` | `- [ ] 반영 · … · 유경 확인 — 사유` |
| 자동 보류 | 검수 `fail`(원문과 어긋남) | `- [-] 보류 · … · 자동 보류 — 어긋난 점` |
| 자동 승인 | 기존 선택지의 갱신 · 새 근거 · 검수 `pass` | `- [x] 반영 · … · 자동 승인 — …` |
| 자동 승인(참고용) | 위와 같되 B등급(타사 사례)이거나 데이터 정책 축이 걸림 | `- [x] 반영 · … · 자동 승인 — 참고용(사유) …` |

참고용은 refs에 근거로 넣을 때 「참고」로 표시한다. 데이터 정책 축의 **판정**(상 · 중 · 하)은 여전히 유경이 한다(CLAUDE.md 6번) — 참고용 승인은 근거를 자료집에 넣는 것까지다. B등급 사례는 ① 동향수집 등급 규칙대로 운영 사례 근거로만 쓰고, 벤더 수치 주장은 쓰지 않는다.

자동 승인은 **체크만** 한다. 원장 · 사실표 반영은 「원장으로 반영」 순서로 가고, 칸이 바뀌면 유경이 승인한다. push는 유경이 정한다. 유경이 승인 화면에서 결정한 후보(`_data/decisions.jsonl`)는 triage가 다시 덮어쓰지 않는다.

## 승인 화면 (맥)

`scripts/review_server.py` — 로컬 서버(127.0.0.1:7360)가 모든 큐 노트 · 검수 · 분류 · 반영 기록을 한 화면(HTML)으로 보여 준다. 「유경 확인」이 맨 위, 「자동 승인(반영 대기)」 · 「자동 보류」 · 「결정함」 · 「반영됨」 순. 카드의 승인 · 보류 · 되돌리기 버튼은 큐 노트의 체크 줄을 바로 고치고 `_data/decisions.jsonl`에 남긴다. 자동 판정도 유경이 뒤집을 수 있다. 실행: 세미나 폴더 `.claude/launch.json`의 `gat-review`, 또는 `python3 scripts/review_server.py`.

## 원장으로 반영 (2026-12-02부터 — 설계 `docs/근거원장_설계.md`)

승인된 후보는 refs에 직접 넣지 않는다. **근거 원장 → 사실표 → refs 렌더**로 간다. refs는 렌더 결과물이라 손으로 고치지 않는다. 선택지당 근거 상한(10건)은 없어졌고, 판단 단위는 칸(선택지 × 보는 항목 32개)이다.

| 단계 | 어디서 | 무엇 |
|---|---|---|
| `ledger_daily.py prep` | VM · 맥 | 승인(자동 · 유경)됐고 아직 원장에 없는 후보 목록 `_data/ledger/todo/{날짜}.json`, 원문 본문 확보 |
| `extract.sh` | VM · 맥 (headless Claude) | 아래 「원장 주장 추출 규칙」대로 `_data/ledger/extract/{날짜}.json` |
| `ledger_daily.py ingest` | VM · 맥 | 스키마 · 원문 인용 검사(못 찾으면 탈락) → 규칙 엔진(`ledger.py`) → `claims.jsonl` 덧붙임. 확인만 있으면 승인 없이 반영, 추가 · 갱신 · 충돌이 생긴 칸은 `pending.json`(바뀐 칸 대기) |
| `summarize.sh` | VM · 맥 (headless Claude) | 아래 「칸 요약 규칙」대로 바뀐 칸의 새 요약 제안 → `ledger_daily.py check-summaries`가 검사 |
| 승인함 「바뀐 칸」 · 「충돌」 탭 | 맥 | 유경이 바뀐 칸 요약을 승인 · 반려하고, 충돌 칸에서 현재 사실을 고른다 |
| `ledger_daily.py build` | 맥만 | 원장 + 승인된 요약 → `facts/*.json` → `render_refs.py`로 refs 렌더. 승인 전 칸은 이전 상태를 그대로 보여 준다. push는 유경 |

"후보 반영해줘"라고 하면 맥에서 위 순서를 돌리고 바뀐 칸 승인을 기다린다. 새 선택지 후보는 원장에 넣지 않는다(선택지 목록은 유경 결정).

## 원장 주장 추출 규칙 (headless Claude가 따른다)

**입력.** `_data/ledger/todo/{날짜}.json`의 후보(각 `page`가 원문 본문 텍스트). 웹은 열지 않는다.

**출처.** URL 하나 = 출처 하나. `{"src": "s-<후보 id>", "url", "title", "publisher", "published": "YYYY-MM-DD 또는 null", "checked": 오늘, "grade": 후보 등급, "via": "candidate:<id>"}`.

**주장.** 확인할 수 있는 사실 하나 = 주장 하나. `{"claim": "c-<후보 id 앞 8자>-<번호>", "src", "area", "option"(감시 선택지 이름 그대로), "item"(보는 항목 id 32개 중 하나 — `ledger.py` ITEMS · `rubric/평가축.md`), "fact_key", "statement"(한국어 한 문장), "quote", "value", "effective", "published", "grade", "reference", "status": "current"}`.
- `quote`는 원문 텍스트에 그대로 있는 문장(200자 이내, 원문 언어). 코드가 원문에서 찾지 못하면 그 주장은 버린다. 원문보다 넓게 말하지 않는다 — 검수 메모(review_note)가 요약의 과장을 지적했으면 원문을 따른다.
- `fact_key`: 소문자 · 숫자 · `-` · `.`. **같은 사실이면 기존 키를 그대로 쓴다**(`facts/*.json`의 claims에서 같은 선택지 · 보는 항목의 키를 먼저 찾는다) — 그래야 새 값이 옛 값을 대체한다. 사건 사실(GA 시점 · 출시 · 재단 소속 · 개명)은 키의 마지막 마디를 `ga` · `launch` · `first-version` · `origin` · `foundation` · `rename`으로, 또는 `-ga`로 끝낸다.
- `value`: 비교할 수 있는 값(상태 GA/프리뷰/종료, 날짜, 가격, 버전, 리전 목록, 예/아니오, 개수)은 정규화해서, 서술형이면 null.
- `effective`: 그 사실이 생긴 날(발행일). 날짜 없는 공식 문서는 오늘.
- B등급 사례 · 참고용 후보는 `reference: true`, 운영 사례 주장만. 벤더 · 고객의 전후 비교 수치는 D라 넣지 않는다.

**출력** — `_data/ledger/extract/{날짜}.json`: `{"sources": [...], "claims": [...], "uncovered": [{"what", "why"}]}`

## 칸 요약 규칙 (headless Claude가 따른다)

- 칸의 현재 주장(status=current)만 근거로 1~3문장(400자 이내, 평서문). 사실마다 `[claim id]`를 단다.
- 숫자 · 날짜 · 가격 · 버전은 인용한 주장의 statement나 value에 있는 것만 쓴다.
- 인용 없는 문장은 두 가지만 허용한다: 이력("이전에는 …였다", 새 숫자 없이)과 부재 메모("… 공개 자료에 없다"). 일반화 · 해석 문장은 쓰지 않는다.
- reference=true 주장을 쓰면 "사례(참고)"라고 밝힌다. 충돌 칸이면 "충돌 — 유경 확인 대기"를 쓰고 어느 쪽도 고르지 않는다. 판정(상 · 중 · 하)은 쓰지 않는다.
- 코드 검사(`ledger.check_summary`): 인용 id가 칸의 현재 주장인가, 숫자 · 날짜가 인용 주장에 있는가, 인용 없는 문장이 허용 범위인가.

## 운영

| 항목 | 값 |
|---|---|
| 실행 | harness-vm 크론 매일 06:30 KST(맥이 꺼져 있어도 돎), 요약 메일은 월요일 실행 때 |
| 메일 | 개인 메일 soda027@gmail.com (`GAT_MAIL_TO`로 바꿈) |
| 로그 | 상태 폴더 `_data/cron.log`, 치명 실패는 `_data/alerts.log` + 경보 메일 |
| 내구성 | 네트워크 게이트는 벽시계 기한(8시간), 같은 날 재실행은 수집분 재활용, 큐레이션 실패 시 큐 노트를 만들지 않고 다음 실행에서 재시도 |

## 하지 않을 것

- refs · 비교표 · `layouts/` · `rubric/`을 무인으로 고치기
- 회사 정보를 검색어 · 설정에 넣기, `private/` 읽기
- 판정 내기, 벤더 자기 우월 주장을 사실로 옮기기
- 수집 범위(① 동향수집 「수집 범위」) 밖 출처를 소스에 추가하기

## 현재 상태

2026-12-02 근거 원장 전환 — 승인 후보는 원장(비공개 `_data/ledger/`) → 사실표(`facts/`) → refs 렌더로 간다. 원문 대조 검수 · 자동 분류(참고용 포함) · 승인함 「바뀐 칸」 · 「충돌」 탭 · refs 직접 수정 커밋 검사 추가. 설계 `docs/근거원장_설계.md`.

신설(2026-10-11). 감시 영역 2개 — ETL · 오케스트레이션(선택지 6), AI · 에이전트 플랫폼(선택지 6, 2026-10-11 추가). 소스 26개(피드 21 · GitHub 릴리스 5). 2026-10-29 추가: GCP 4(Data Analytics · AI&ML 블로그, Vertex AI · BigQuery 릴리스 노트), Palantir 블로그, Gartner 발표(뉴스룸이 403이라 Google News RSS site:gartner.com 경유 — 유경 결정, 수집 10건 실측). Azure 업데이트 RSS는 403이라 뺐다 — Azure 선택지가 있는 영역을 수집할 때 대체 피드를 찾는다.

자료(PDF) 수집 추가(2026-10-29) — 후보의 백서 · 보고서 PDF 자동 다운로드와 `doc_pages` 소스 타입. AWS 백서 목록 · CNCF reports는 JS 렌더링이라 `doc_pages`에 못 넣었다(확인 2026-10-29) — 백서류는 주로 피드 발표 글 본문에서 회수되고, 정적 자료 페이지를 찾으면 그때 등록한다.

Zotero 그룹 등록 추가(2026-10-29) — **유경 액션 1회 대기**: zotero.org/groups/new 에서 비공개 그룹(이름 `governed-arch-refs` 권장, Membership: closed)을 만들면 다음 실행부터 자동 탐색·등록된다(기존 API 키의 groups 권한은 all write로 확인). 그룹 생성 전에는 매 실행 "등록 보류" 로그만 남는다.
