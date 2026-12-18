# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 2b: show the text around a search term in one provider's policy file.
# Usage: python 02_grep_context.py snap_post OpenAI "likeness|consent" 8
# With no arguments (e.g. the PyCharm Run button) it asks for the provider and the search term.
import re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 3:
    snap, p, pat = sys.argv[1], sys.argv[2], sys.argv[3]
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 8
else:
    snap = input("Snapshot [snap_post]: ").strip() or "snap_post"
    print("Providers:", ", ".join(f[:-3] for f in sorted(os.listdir(os.path.join(HERE, "data", snap))) if f.endswith(".md")))
    p = input("Provider (e.g. OpenAI): ").strip()
    pat = input("Search term, regex allowed (e.g. likeness|consent): ").strip()
    n = int(input("Max results [8]: ").strip() or 8)

t = re.sub(r"\s+", " ", open(os.path.join(HERE, "data", snap, p + ".md"), encoding="utf-8").read())
found = 0
for m in re.finditer(pat, t, re.I):
    print("…", t[max(0, m.start() - 250): m.end() + 250], "…\n")
    found += 1
    if found >= n: break
print(f"{found} match(es) shown for '{pat}' in {p} ({snap})")
