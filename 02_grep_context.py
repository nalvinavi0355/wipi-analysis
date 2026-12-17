# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 2b: show context around a regex in one provider snapshot.
# Usage: python 02_grep_context.py snap_post OpenAI 'likeness|consent' 8
import re,sys
snap,p,pat=sys.argv[1],sys.argv[2],sys.argv[3]; n=int(sys.argv[4]) if len(sys.argv)>4 else 8
t=re.sub(r'\s+',' ',open(f'data/{snap}/{p}.md').read())
seen=0
for m in re.finditer(pat,t,re.I):
    s=max(0,m.start()-200); print('  …',t[s:m.end()+250].strip(),'…'); seen+=1
    if seen>=n: break
