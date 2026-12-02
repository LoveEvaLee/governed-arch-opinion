#!/bin/bash
# 원장 주장 추출 — 승인 후보에서 출처 · 주장을 뽑는다(headless claude). 판정은 ledger_daily.py ingest가 한다.
# 사용법: extract.sh YYYY-MM-DD   (prep이 만든 todo가 있을 때만 돈다. 실패해도 0 — 다음 실행에서 다시)
export PATH="/opt/homebrew/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin${PATH:+:$PATH}"
SCRIPTS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; SKILL_DIR="$(dirname "$SCRIPTS")"
export GAT_REPO="${GAT_REPO:-$(cd "$SKILL_DIR/../../.." && pwd)}"
export GAT_STATE="${GAT_STATE:-$HOME/한양대학교/governed-arch-trend}"
LD="$GAT_STATE/_data/ledger"; D="$1"; TODO="$LD/todo/$D.json"; OUT="$LD/extract/$D.json"
[ -f "$TODO" ] || { echo "[extract] $D todo 없음"; exit 0; }
N=$(python3 -c "import json;print(len(json.load(open('$TODO'))))"); [ "$N" = "0" ] && { echo "[extract] $D 넣을 후보 0건"; exit 0; }
[ -f "$OUT" ] && { echo "[extract] $D 추출 결과 있음 — 생략"; exit 0; }
if [ -z "$CLAUDE_CODE_OAUTH_TOKEN" ] && command -v security >/dev/null 2>&1; then
  T=$(security find-generic-password -s claude-oauth-token -w 2>/dev/null); [ -n "$T" ] && export CLAUDE_CODE_OAUTH_TOKEN="$T"; fi
CLAUDE_BIN="${CLAUDE_BIN:-$(command -v claude 2>/dev/null)}"
for c in "$HOME/.local/bin/claude" /root/.local/bin/claude /opt/homebrew/bin/claude; do [ -z "$CLAUDE_BIN" ] && [ -x "$c" ] && CLAUDE_BIN="$c"; done
[ -z "$CLAUDE_BIN" ] && { echo "[extract] claude 없음 — 생략"; exit 0; }
mkdir -p "$LD/extract"
PROMPT="governed-arch-trend 원장 주장 추출. $SKILL_DIR/SKILL.md 의 「원장 주장 추출 규칙」만 따른다. 입력: $TODO (승인 후보 ${N}건, 각 page가 원문 본문). 기존 사실 키는 $GAT_REPO/facts/*.json 의 claims에서 같은 선택지 · 보는 항목의 fact_key를 찾아 같은 사실이면 그대로 쓴다. 출력: $OUT (스키마는 SKILL.md). 웹은 열지 말고 refs · facts는 고치지 마라. 파일 저장 외 설명 생략."
for try in 1 2; do
  echo "[extract] $D 추출 (후보 ${N}건, 시도 $try)"
  (cd "$GAT_STATE" && "$CLAUDE_BIN" -p "$PROMPT" --permission-mode acceptEdits --add-dir "$GAT_REPO" >/dev/null 2>&1)
  python3 -c "import json,sys;d=json.load(open('$OUT'));sys.exit(0 if isinstance(d.get('claims'),list) else 1)" 2>/dev/null && { echo "[extract] $D 완료"; exit 0; }
  rm -f "$OUT"; sleep 10
done
echo "[extract] $D 실패 — 다음 실행에서 다시"; exit 0
