# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 2a: keyword search per indicator group to find candidate evidence
#          (an aid to manual coding, not automatic scoring).
# Usage (all optional):  python 02_evidence_search.py [snap_post|snap_pre] ["OpenAI|Google"] [A,C]
# With no arguments (e.g. the PyCharm Run button) it searches snap_post, all 14 providers,
# all indicator groups, and writes the result to output/evidence_snap_post.txt
import re, json, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
snap  = sys.argv[1] if len(sys.argv) > 1 else "snap_post"
provs = sys.argv[2].split("|") if len(sys.argv) > 2 else list(json.load(open(os.path.join(HERE, "data", "providers.json"), encoding="utf-8")))
inds  = sys.argv[3].split(",") if len(sys.argv) > 3 else None
MAX_HITS = 6   # sentences shown per provider and group

P = {
 "A":  r"(real|actual|identifiable|specific|living)\s+(person|people|individual|human)|likeness|without (their|his|her|the|that|such|an individual'?s?|a person'?s?) [a-z' ]{0,20}(consent|permission|authori[sz]ation)|impersonat|deepfake|non-?consensual|intimate (image|imagery)|nudif|undress|sexually explicit|nud(e|ity)|sexuali[sz]|pornograph|obscen|privacy (of|or|and|rights)|personality rights|rights? (to|of) privacy|publicity rights|right (of|to) publicity|portrait|defam|libel|manipulat\\w* (images?|photos?|media|content)|(images?|photos?) .{0,40}manipulat",
 "B":  r"relig|\bfaith\b|hijab|headscarf|\bveil|\bwom[ae]n\b|gender|misogyn",
 "C":  r"report (it|abuse|violations?|content|concerns?|a violation)|to report|notify us|takedown|take down|complain|\bflag|abuse@|safety@|trust ?& ?safety|form at|request (the )?removal|remove (the )?content|within \d+|appeal",
 "D1": r"suspend|terminat|\bban\b",
 "D2": r"filter|safety (system|measure|mitigation|classifier)|moderat|classifier|safeguard|guardrail|refuse to generate|block",
 "D3": r"watermark|C2PA|provenance|metadata|labell?ed|content credential|SynthID|disclos[a-z]* (that|when).{0,40}(AI|generated|synthetic)|(AI|machine)[- ]generated",
 "E":  r"transparency report|Digital Services Act|\bDSA\b|Online Safety Act|AI Act|NCMEC|law enforcement|Take It Down",
}

src_dir = os.path.join(HERE, "data", snap)
if not os.path.isdir(src_dir):
    sys.exit(f"{src_dir} not found. Run 01_extract_snapshots.py first.")

lines = []
for p in provs:
    t = open(os.path.join(src_dir, p + ".md"), encoding="utf-8").read()
    t = re.sub(r"\s+", " ", t)
    sents = re.split(r'(?<=[.;:!?])\s+(?=[A-Z(•\-*"“])', t)
    lines.append(f"\n######## {p}")
    for k, pat in P.items():
        if inds and k not in inds:
            continue
        hits, seen = [], set()
        for s in sents:
            if re.search(pat, s, re.I) and s[:80] not in seen:
                seen.add(s[:80]); hits.append(s.strip()[:300])
        lines.append(f"--- {k} ({len(hits)} sentences)")
        lines += [f"  * {h}" for h in hits[:MAX_HITS]]

report = "\n".join(lines)
print(report)
os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
out = os.path.join(HERE, "output", f"evidence_{snap}.txt")
open(out, "w", encoding="utf-8").write(report)
print(f"\nSaved to {out}")
