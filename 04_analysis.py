# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 4: compute WIPI, hypothesis tests (H1-H4, EA1, EA2), coding sheet and heatmap.
# Usage: python 04_analysis.py [path-to-FMTI-Dec2025-folder]
#   FMTI data: https://github.com/stanford-crfm/fmti (Dec2025/Dec2025_scores.csv, Dec2025_indicators.csv)
import os, sys, math, itertools
import numpy as np, pandas as pd, scipy.stats as st
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from coding import C, PRE, CAT, IND

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output"); os.makedirs(OUT, exist_ok=True)
M  = {p: [C[p][k][0] for k in IND] for p in C}
MP = {p: [PRE[p][k][0] for k in IND] for p in PRE}
P  = list(M)
DIMS = {"A": (0, 3), "B": (3, 6), "C": (6, 10), "D": (10, 13), "E": (13, 14)}

def wilcoxon(a, b, label):
    a, b = np.asarray(a, float), np.asarray(b, float); d = a - b; n = int((d != 0).sum())
    res = st.wilcoxon(a, b, zero_method="wilcox")
    mu, sd = n*(n+1)/4, math.sqrt(n*(n+1)*(2*n+1)/24); r = abs((res.statistic-mu)/sd)/math.sqrt(n)
    print(f"{label}: mean {a.mean():.2f} vs {b.mean():.2f}; +{(d>0).sum()} -{(d<0).sum()} ={(d==0).sum()}; "
          f"W={res.statistic:.0f}, n={n}, p={res.pvalue:.4f}, r={r:.2f}")

def wilson(k, n, z=1.96):
    p = k/n; den = 1 + z*z/n; c = (p + z*z/(2*n))/den
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return max(0, c-h), min(1, c+h)

# ---------- Descriptives ----------
W = np.array([sum(M[p]) for p in P])
print(f"WIPI: mean {W.mean():.2f}, SD {W.std(ddof=1):.2f}, median {np.median(W)}, range {W.min()}-{W.max()}, mean% {W.mean()/28*100:.1f}")
for d, (s, e) in DIMS.items():
    x = [sum(M[p][s:e])/(2*(e-s))*100 for p in P]; print(f"  dim {d}: mean {np.mean(x):.1f}%")
print("Indicator counts (score 0/1/2):")
for i, k in enumerate(IND):
    col = [M[p][i] for p in P]; print(f"  {k}: {[col.count(v) for v in (0,1,2)]}")
dimw = [np.mean([sum(M[p][s:e])/(2*(e-s)) for s, e in DIMS.values()]) for p in P]
print("Sensitivity (equal dimension weights) Spearman rho:", round(st.spearmanr(W, dimw)[0], 3))

# ---------- H1: A2 vs A3 ----------
wilcoxon([M[p][1] for p in P], [M[p][2] for p in P], "H1 A2 vs A3")

# ---------- H2: proportions ----------
n = len(P)
for label, k in [("B1 = 2", sum(M[p][3] == 2 for p in P)), ("B1 >= 1", sum(M[p][3] >= 1 for p in P)),
                 ("B2 >= 1", sum(M[p][4] >= 1 for p in P)), ("B3 >= 1", sum(M[p][5] >= 1 for p in P))]:
    lo, hi = wilson(k, n); print(f"H2 {label}: {k}/{n}, 95% CI {lo:.3f}-{hi:.3f}")

# ---------- H3: Kruskal-Wallis + Dunn (Holm) ----------
df = pd.DataFrame({"p": P, "cat": [CAT[p] for p in P], "w": W}); df["r"] = st.rankdata(df.w)
print(df.groupby("cat").w.agg(["mean", "median", "count"]))
H, pv = st.kruskal(*[g.w.values for _, g in df.groupby("cat")])
print(f"H3 Kruskal-Wallis H={H:.3f}, p={pv:.4f}, eps2={H/((n**2-1)/(n+1)):.3f}")
N = len(df); T = sum(t**3 - t for t in df.w.value_counts()); pairs = []
for a, b in itertools.combinations(df.cat.unique(), 2):
    na, nb = (df.cat == a).sum(), (df.cat == b).sum()
    se = math.sqrt((N*(N+1)/12 - T/(12*(N-1)))*(1/na + 1/nb))
    z = (df[df.cat == a].r.mean() - df[df.cat == b].r.mean())/se
    pairs.append([a, b, z, 2*(1 - st.norm.cdf(abs(z)))])
order = sorted(range(len(pairs)), key=lambda i: pairs[i][3]); prev = 0
for j, i in enumerate(order):
    prev = min(1, max(prev, (len(pairs)-j)*pairs[i][3])); pairs[i].append(prev)
for a, b, z, p_, ph in pairs: print(f"  Dunn {a} vs {b}: z={z:.2f}, p={p_:.4f}, p_holm={ph:.4f}")

# ---------- H4: user-facing (A) vs victim-facing (C) ----------
wilcoxon([np.mean(M[p][0:3]) for p in P], [np.mean(M[p][6:10]) for p in P], "H4 A-mean vs C-mean")

# ---------- EA1: before/after ----------
wilcoxon([sum(M[p]) for p in P], [sum(MP[p]) for p in P], "EA1 post vs pre")
for p in P:
    ch = [(IND[i], MP[p][i], M[p][i]) for i in range(14) if MP[p][i] != M[p][i]]
    if ch: print("  changed", p, ch)

# ---------- EA2: FMTI ----------
def find_fmti():
    if len(sys.argv) > 1:
        return sys.argv[1]
    # look in this folder, its parent, and one level below each, for Dec2025_scores.csv
    import glob
    for base in [HERE, os.path.dirname(HERE)]:
        for pat in ["fmti/Dec2025", "*/Dec2025", "Dec2025", "*/*/Dec2025"]:
            for d in glob.glob(os.path.join(base, pat)):
                if os.path.isfile(os.path.join(d, "Dec2025_scores.csv")):
                    return d
    return os.path.join(HERE, "fmti", "Dec2025")
fdir = find_fmti()
if os.path.isfile(os.path.join(fdir, "Dec2025_scores.csv")):
    print("FMTI data:", fdir)
    ind = pd.read_csv(os.path.join(fdir, "Dec2025_indicators.csv"))
    sc = pd.read_csv(os.path.join(fdir, "Dec2025_scores.csv")).set_index("Indicator")
    aup = ind[ind.Subdomain.str.strip() == "Acceptable use policy"].Indicator.tolist()
    ext = aup + ind[ind.Subdomain.str.strip() == "Model Behavior Policy"].Indicator.tolist()
    fmap = {"OpenAI": "OpenAI", "Google": "Google", "xAI": "xAI", "Mistral AI": "Mistral",
            "Alibaba (Qwen)": "Alibaba", "Midjourney": "Midjourney"}
    w = [sum(M[p]) for p in fmap]
    for lab, cols in [("AUP (5)", aup), ("AUP+MBP (9)", ext)]:
        f = [sc.loc[cols, c].astype(float).sum() for c in fmap.values()]
        r = st.spearmanr(w, f); print(f"EA2 FMTI {lab}: rho={r[0]:.2f}, p={r[1]:.3f}, n={len(w)}")
else:
    print(f"EA2 skipped: Dec2025_scores.csv not found (expected in {fdir}).\n"
          "  In the MIPI folder run: git clone https://github.com/stanford-crfm/fmti")

# ---------- Coding sheet ----------
rows = []
for snap, D, commit in [("POST", C, "f6b9719f6c2c5af8a6aaf53086d8372e4e1cd028"),
                        ("PRE", PRE, "2fed4c216a26310c4bc1a7b6aba35532c84c3b3a")]:
    for p in D:
        for k in IND:
            s, e = D[p][k]
            rows.append(dict(snapshot=snap, commit=commit, provider=p, category=CAT[p], indicator=k, score=s,
                             evidence_excerpt=e if s > 0 else "", coder="C1 (provisional)",
                             coder2_score="", agreed_score="", notes=""))
cs = pd.DataFrame(rows)
wide = cs[cs.snapshot == "POST"].pivot(index="provider", columns="indicator", values="score")[IND]
wide["WIPI"] = wide.sum(axis=1); wide["WIPI_%"] = (wide.WIPI/28*100).round(1)
wide.insert(0, "category", [CAT[p] for p in wide.index])
wide["WIPI_pre"] = cs[cs.snapshot == "PRE"].groupby("provider").score.sum()
wide["change"] = wide.WIPI - wide.WIPI_pre
wide = wide.sort_values("WIPI", ascending=False)
with pd.ExcelWriter(os.path.join(OUT, "WIPI_coding_sheet.xlsx")) as xw:
    wide.to_excel(xw, sheet_name="WIPI_summary"); cs.to_excel(xw, sheet_name="coding_long", index=False)
cs.to_csv(os.path.join(OUT, "WIPI_coding_long.csv"), index=False)

# ---------- Heatmap ----------
Hm = wide[IND].values
fig, ax = plt.subplots(figsize=(9, 5.6), dpi=200)
ax.imshow(Hm, cmap=ListedColormap(["#f1f1f1", "#9ecae1", "#2166ac"]), vmin=0, vmax=2, aspect="auto")
ax.set_xticks(range(14)); ax.set_xticklabels(IND, fontsize=8)
ax.set_yticks(range(len(wide))); ax.set_yticklabels([f"{p} ({w})" for p, w in zip(wide.index, wide.WIPI)], fontsize=8)
for i in range(Hm.shape[0]):
    for j in range(14):
        ax.text(j, i, int(Hm[i, j]), ha="center", va="center", fontsize=7, color="white" if Hm[i, j] == 2 else "#333")
for x in [2.5, 5.5, 9.5, 12.5]: ax.axvline(x, color="k", lw=0.8)
ax.set_xticks(np.arange(-.5, 14, 1), minor=True); ax.set_yticks(np.arange(-.5, len(wide), 1), minor=True)
ax.grid(which="minor", color="white", lw=1); ax.tick_params(which="minor", length=0)
ax.set_title("Indicator scores by provider (0 = not mentioned, 1 = general, 2 = explicit); WIPI in brackets", fontsize=9)
plt.tight_layout(); plt.savefig(os.path.join(OUT, "fig_heatmap.png"))
print("Saved output/WIPI_coding_sheet.xlsx, output/WIPI_coding_long.csv, output/fig_heatmap.png")
