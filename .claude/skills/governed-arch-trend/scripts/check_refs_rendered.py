"""refs가 사실표 렌더 결과와 같은지 검사한다(사람이 refs를 직접 고쳤는지). 다르면 1로 끝난다.
공개 저장소 pre-commit 훅이 부른다: refs/ 또는 facts/가 커밋에 들어갈 때."""
import os
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).parent
REPO = HERE.parent.parent.parent.parent
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, GAT_REFS_OUT=tmp, PYTHONDONTWRITEBYTECODE="1")
    subprocess.run([sys.executable, str(HERE / "render_refs.py")], env=env, check=True, capture_output=True)
    bad = [p.name for p in pathlib.Path(tmp).glob("*.md")
           if p.read_text(encoding="utf-8") != (REPO / "refs" / p.name).read_text(encoding="utf-8")]
if bad:
    print("refs가 사실표 렌더 결과와 다르다: " + ", ".join(bad))
    print("refs는 직접 고치지 않는다 — 원장 · 사실표를 고치고 render_refs.py로 다시 만든다(docs/근거원장_설계.md 7절).")
    sys.exit(1)
print("refs = 사실표 렌더 결과")
