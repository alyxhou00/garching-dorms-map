"""Give every script and stylesheet URL in index.html a new ?v= so browsers drop their cached copies.

Run before publishing:  python tools/bump_version.py
"""
import re
import time
from pathlib import Path

page = Path(__file__).resolve().parent.parent / "index.html"
v = time.strftime("%Y%m%d%H%M")
text, n = re.subn(r"\?v=[\w-]+", f"?v={v}", page.read_text(encoding="utf-8"))
page.write_text(text, encoding="utf-8", newline="\n")
print(f"index.html: {n} URLs now end in ?v={v}")
