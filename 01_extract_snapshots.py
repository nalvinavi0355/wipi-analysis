# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 1: extract policy snapshots from a local clone of OpenTermsArchive/genai-contrib-versions.
# Usage: python 01_extract_snapshots.py [path-to-repo] [pre_commit] [post_commit]
# With no arguments it uses ./genai-contrib-versions and the article's two commits.
import json, subprocess, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# Defaults: repo cloned next to this script, and the two commits used in the article.
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "genai-contrib-versions")
PRE  = sys.argv[2] if len(sys.argv) > 2 else "2fed4c216a26310c4bc1a7b6aba35532c84c3b3a"   # 28 Dec 2025
POST = sys.argv[3] if len(sys.argv) > 3 else "f6b9719f6c2c5af8a6aaf53086d8372e4e1cd028"   # 17 Dec 2026
if not os.path.isdir(os.path.join(REPO, ".git")):
    sys.exit(f"Open Terms Archive repository not found at: {REPO}\n"
             "Clone it first (in this folder):\n"
             "  git clone https://github.com/OpenTermsArchive/genai-contrib-versions")
INCL = {"Terms of Service.md", "Acceptable Use Policy.md", "Community Guidelines.md"}
prov = json.load(open(os.path.join(HERE, "data", "providers.json"), encoding="utf-8"))

def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

for label, commit in [("pre", PRE), ("post", POST)]:
    out = os.path.join(HERE, "data", f"snap_{label}")
    os.makedirs(out, exist_ok=True)
    meta = []
    for p, info in prov.items():
        texts = []
        for d in info["dirs"]:
            for f in git("ls-tree", "--name-only", commit, d + "/").split("\n"):
                if os.path.basename(f) in INCL:
                    t = git("show", f"{commit}:{f}")
                    date = git("log", "-1", "--format=%ad", "--date=short", commit, "--", f).strip()
                    texts.append(f"\n\n##### DOC: {f} (version {date})\n\n" + t)
                    meta.append(dict(provider=p, category=info["cat"], doc=f, version_date=date, words=len(t.split())))
        open(os.path.join(out, f"{p}.md"), "w", encoding="utf-8").write("".join(texts))
    json.dump(meta, open(os.path.join(out, "meta.json"), "w", encoding="utf-8"), indent=1)
    print(label, {p: sum(m["words"] for m in meta if m["provider"] == p) for p in prov})
