"""Quick Fix, Three Days Later — one status line from a cheerful agent.

The joke: undented corporate cheer reporting a five-minute fix that became
a three-day rewrite, with the bug itself promoted rather than fixed.
"""
import os

LINE = (
    "Great news: the quick fix is in! It only took three days and a total "
    "rewrite, and the original bug has been promoted to 'intended behaviour' "
    "with its own documentation."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
