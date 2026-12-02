#!/bin/bash
# 바뀐 칸 요약 제안 — 승인 대기 칸(pending)마다 새 요약을 쓴다(headless claude). 검사는 ledger_daily.py check-summaries.
export PATH="/opt/homebrew/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin${PATH:+:$PATH}"
SCRIPTS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; SKILL_DIR="$(dirname "$SCRIPTS")"
export GAT_REPO="${GAT_REPO:-$(cd "$SKILL_DIR/../../.." && pwd)}"
export GAT_STATE="${GAT_STATE:-$HOME/한양대학교/governed-arch-trend}"
LD="$GAT_STATE/_data/ledger"
N=$(python3 -c "
import json
p=json.load(open('$LD/pending.json')) if __import__('os').path.exists('$LD/pending.json') else {}
q=json.load(open('$LD/proposals.json')) if __import__('os').path.exists('$LD/proposals.json') else {}
print(sum(1 for k in p if k not in q or q[k].get('problems')))")
[ "$N" = "0" ] && { echo "[summarize] 새로 쓸 칸 없음"; exit 0; }
if [ -z "$CLAUDE_CODE_OAUTH_TOKEN" ] && command -v security >/dev/null 2>&1; then
  T=$(security find-generic-password -s claude-oauth-token -w 2>/dev/null); [ -n "$T" ] && export CLAUDE_CODE_OAUTH_TOKEN="$T"; fi
CLAUDE_BIN="${CLAUDE_BIN:-$(command -v claude 2>/dev/null)}"
for c in "$HOME/.local/bin/claude" /root/.local/bin/claude /opt/homebrew/bin/claude; do [ -z "$CLAUDE_BIN" ] && [ -x "$c" ] && CLAUDE_BIN="$c"; done
[ -z "$CLAUDE_BIN" ] && { echo "[summarize] claude 없음 — 생략"; exit 0; }
PROMPT="governed-arch-trend 칸 요약 제안. $SKILL_DIR/SKILL.md 의 「칸 요약 규칙」만 따른다. 대상: $LD/pending.json 의 칸 가운데 $LD/proposals.json 에 없거나 problems가 있는 ${N}칸. 칸의 현재 주장은 $LD/claims.jsonl(같은 claim id의 마지막 줄이 현재 상태, status=current만)에서, 지금 요약은 $GAT_REPO/facts/*.json 의 cells에서 읽는다. 출력: $LD/proposals.json 에 칸마다 {\"summary\": 새 요약, \"old\": 지금 요약} 을 써 넣는다(다른 칸은 그대로 둔다). refs · facts · claims.jsonl은 고치지 마라. 파일 저장 외 설명 생략."
for try in 1 2; do
  echo "[summarize] ${N}칸 (시도 $try)"
  (cd "$GAT_STATE" && "$CLAUDE_BIN" -p "$PROMPT" --permission-mode acceptEdits --add-dir "$GAT_REPO" >/dev/null 2>&1)
  python3 "$SCRIPTS/ledger_daily.py" check-summaries && break
done
exit 0
