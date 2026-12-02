#!/bin/bash
# 원문 대조 검수 — 날짜마다 headless claude 한 번. 큐레이터와 다른 호출(자기 검수 금지).
# 사용법: review.sh YYYY-MM-DD   (본문 텍스트가 있고 검수 결과가 아직 없는 날짜만 돈다)
# 실패해도 0으로 끝난다 — 검수 결과가 없으면 triage가 전부 '유경 확인'으로 둔다(안전한 쪽).
export PATH="/opt/homebrew/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin${PATH:+:$PATH}"
SCRIPTS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPTS")"
export GAT_REPO="${GAT_REPO:-$(cd "$SKILL_DIR/../../.." && pwd)}"
export GAT_STATE="${GAT_STATE:-$HOME/한양대학교/governed-arch-trend}"
DATA="$GAT_STATE/_data"
D="$1"
[ -z "$D" ] && { echo "사용법: review.sh YYYY-MM-DD"; exit 0; }
# 본문은 있는데 검수 결과가 없는 id만 — 규칙이 넓어져 대상이 늘면 그만큼만 추가로 검수하고 기존 결과에 합친다
IDS=$(python3 - "$DATA" "$D" <<'PY'
import json, os, sys, glob
data, d = sys.argv[1], sys.argv[2]
have = set()
rp = os.path.join(data, "review", d + ".json")
if os.path.exists(rp):
    have = {r["id"] for r in json.load(open(rp)).get("reviews", [])}
ids = [os.path.basename(p)[:-4] for p in sorted(glob.glob(os.path.join(data, "pages", d, "*.txt")))]
print(" ".join(i for i in ids if i not in have))
PY
)
N=$(echo $IDS | wc -w | tr -d ' ')
[ "$N" = "0" ] && { echo "[review] $D 새로 대조할 본문 없음 — 생략"; exit 0; }
OUT="$DATA/review/$D.json"; [ -f "$OUT" ] && OUT="$DATA/review/$D.add.json"

if [ -z "$CLAUDE_CODE_OAUTH_TOKEN" ] && command -v security >/dev/null 2>&1; then
  T=$(security find-generic-password -s claude-oauth-token -w 2>/dev/null); [ -n "$T" ] && export CLAUDE_CODE_OAUTH_TOKEN="$T"
fi
CLAUDE_BIN="${CLAUDE_BIN:-$(command -v claude 2>/dev/null)}"
for c in "$HOME/.local/bin/claude" /root/.local/bin/claude /opt/homebrew/bin/claude; do [ -z "$CLAUDE_BIN" ] && [ -x "$c" ] && CLAUDE_BIN="$c"; done
[ -z "$CLAUDE_BIN" ] && { echo "[review] claude 없음 — 검수 생략(전부 유경 확인)"; exit 0; }

mkdir -p "$DATA/review"
PROMPT="governed-arch-trend 원문 대조 검수. $SKILL_DIR/SKILL.md 의 「원문 대조 검수 규칙」만 따른다. 입력: $DATA/digests/$D.json 의 후보 가운데 id가 [$IDS] 인 ${N}건만. 본문은 $DATA/pages/$D/{id}.txt (웹은 열지 마라). related_evidence는 $GAT_REPO/refs/ 의 해당 파일에서 읽기만 한다 — refs와 digest를 고치지 마라. 출력: $OUT (스키마는 SKILL.md, date=$D, 위 ${N}건만). 파일 저장 외 설명 생략."
for try in 1 2; do
  echo "[review] $D 검수 (본문 ${N}건, 시도 $try)"
  (cd "$GAT_STATE" && "$CLAUDE_BIN" -p "$PROMPT" --permission-mode acceptEdits --add-dir "$GAT_REPO" >/dev/null 2>&1)
  if python3 -c "import json,sys;d=json.load(open('$OUT'));sys.exit(0 if isinstance(d.get('reviews'),list) else 1)" 2>/dev/null; then
    if [ "$OUT" != "$DATA/review/$D.json" ]; then
      python3 -c "
import json;b='$DATA/review/$D.json';a=json.load(open('$OUT'));d=json.load(open(b))
ids={r['id'] for r in d['reviews']};d['reviews']+=[r for r in a['reviews'] if r['id'] not in ids]
json.dump(d,open(b,'w'),ensure_ascii=False,indent=1)" && rm -f "$OUT"
    fi
    echo "[review] $D 완료 (${N}건)"; exit 0
  fi
  rm -f "$OUT"; sleep 10
done
echo "[review] $D 검수 실패 — 이 날짜 후보는 전부 유경 확인"
exit 0
