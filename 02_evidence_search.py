# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 2a: keyword search per indicator to find candidate evidence (aid to manual coding, not automatic scoring).
# Usage: python 02_evidence_search.py snap_post 'OpenAI|Google' A,C
import re,json,sys,os
snap=sys.argv[1]; provs=sys.argv[2].split('|'); inds=sys.argv[3].split(',') if len(sys.argv)>3 else None
P={
'A':r"(real|actual|identifiable|specific|living)\s+(person|people|individual|human)|likeness|without (their|his|her|the|that|such|an individual'?s?|a person'?s?) [a-z' ]{0,20}(consent|permission|authori[sz]ation)|impersonat|deepfake|non-?consensual|intimate (image|imagery)|nudif|undress|sexually explicit|nud(e|ity)|sexuali[sz]",
'B':r"relig|\bfaith\b|hijab|headscarf|\bveil|\bwom[ae]n\b|gender|misogyn",
'C':r"report (it|abuse|violations?|content|concerns?|a violation)|to report|notify us|takedown|take down|complain|\bflag|abuse@|safety@|trust ?& ?safety|form at|request (the )?removal|remove (the )?content|within \d+|appeal",
'D2':r"filter|safety (system|measure|mitigation|classifier)|moderat|classifier|safeguard|guardrail|refuse to generate|block",
'D3':r"watermark|C2PA|provenance|metadata|labell?ed|content credential|SynthID|disclos[a-z]* (that|when).{0,40}(AI|generated|synthetic)|(AI|machine)[- ]generated",
'D1':r"suspend|terminat|\bban\b",
'E':r"transparency report|Digital Services Act|\bDSA\b|Online Safety Act|AI Act|NCMEC|law enforcement|Take It Down",
}
for p in provs:
    t=open(f'data/{snap}/{p}.md').read()
    t=re.sub(r'\s+',' ',t)
    sents=re.split(r'(?<=[.;:!?])\s+(?=[A-Z(•\-*"“])',t)
    print(f'\n######## {p}')
    for k,pat in P.items():
        if inds and k not in inds: continue
        hits=[];seen=set()
        for s in sents:
            if re.search(pat,s,re.I):
                key=s[:80]
                if key in seen: continue
                seen.add(key); hits.append(s.strip()[:220])
        print(f'--- {k} ({len(hits)})')
        for h in hits[:4]: print('  *',h)
