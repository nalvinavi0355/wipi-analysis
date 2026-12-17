# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 1: extract policy snapshots from a local clone of OpenTermsArchive/genai-contrib-versions.
# Usage: python 01_extract_snapshots.py <path-to-repo> <pre_commit> <post_commit>
import json, subprocess, os, sys

REPO, PRE, POST = sys.argv[1], sys.argv[2], sys.argv[3]
HERE = os.path.dirname(os.path.abspath(__file__))
INCL = {"Terms of Service.md", "Acceptable Use Policy.md", "Community Guidelines.md"}
prov = json.load(open(os.path.join(HERE, "data", "providers.json")))

def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True).stdout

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
        open(os.path.join(out, f"{p}.md"), "w").write("".join(texts))
    json.dump(meta, open(os.path.join(out, "meta.json"), "w"), indent=1)
    print(label, {p: sum(m["words"] for m in meta if m["provider"] == p) for p in prov})
