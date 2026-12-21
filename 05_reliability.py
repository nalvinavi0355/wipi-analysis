# Women's Image Protection Index (WIPI) - cross-provider content analysis
# Author: Alvin Armein (Universitas Sumatera Utara)
# Step 5: inter-coder reliability between coder 1 (coding.py) and coder 2 (returned coding sheet).
# Usage: python 05_reliability.py WIPI_coder2_<name>.xlsx
# Output: overall and per-indicator Krippendorff's alpha (ordinal), Gwet's AC1, % agreement,
#         and output/disagreements.xlsx listing every cell to discuss.
import os, sys
import numpy as np, pandas as pd
from coding_coder1 import C, IND   # coder 1 scores before reconciliation

CATS = [0, 1, 2]

def kripp_alpha_ordinal(a, b):
    """Krippendorff's alpha, ordinal metric, two coders, no missing values."""
    a, b = np.asarray(a, int), np.asarray(b, int)
    o = np.zeros((3, 3))                       # coincidence matrix
    for x, y in zip(a, b):
        o[x, y] += 1; o[y, x] += 1
    n_c = o.sum(axis=1); n = n_c.sum()
    if (n_c > 0).sum() < 2:                     # only one category used: alpha undefined
        return np.nan
    d2 = np.zeros((3, 3))                       # ordinal distance
    for c in CATS:
        for k in CATS:
            lo, hi = min(c, k), max(c, k)
            d2[c, k] = (n_c[lo:hi + 1].sum() - (n_c[c] + n_c[k]) / 2) ** 2
    Do = (o * d2).sum() / n
    De = (np.outer(n_c, n_c) * d2).sum() / (n * (n - 1))
    return 1 - Do / De if De > 0 else np.nan

def gwet_ac1(a, b):
    a, b = np.asarray(a, int), np.asarray(b, int)
    pa = (a == b).mean(); q = len(CATS)
    pi = np.array([((a == k).mean() + (b == k).mean()) / 2 for k in CATS])
    pe = (pi * (1 - pi)).sum() / (q - 1)
    return (pa - pe) / (1 - pe) if pe < 1 else np.nan

def report(a, b):
    return dict(n=len(a), agree_pct=round(float(100 * np.mean(np.asarray(a) == np.asarray(b))), 1),
                alpha_ordinal=round(float(kripp_alpha_ordinal(a, b)), 3), gwet_ac1=round(float(gwet_ac1(a, b)), 3))

if __name__ == "__main__":
    HERE = os.path.dirname(os.path.abspath(__file__))
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        # No argument (e.g. PyCharm Run button): use the newest returned sheet in this folder,
        # i.e. WIPI_coder2_<name>.xlsx, not the blank WIPI_coder2_sheet.xlsx template.
        import glob
        cands = [f for f in glob.glob(os.path.join(HERE, "WIPI_coder2_*.xlsx")) + glob.glob(os.path.join(HERE, "data", "WIPI_coder2_*.xlsx"))
                 if os.path.basename(f) != "WIPI_coder2_sheet.xlsx"]
        if not cands:
            sys.exit("No returned coder-2 sheet found.\n"
                     "Save the second coder's file in this folder as WIPI_coder2_<name>.xlsx, then run again\n"
                     "(or run: python 05_reliability.py <path-to-file.xlsx>).")
        path = max(cands, key=os.path.getmtime)
    print("Coder-2 file:", path)
    c2 = pd.read_excel(path, sheet_name="3_Coding")
    c2 = c2.rename(columns={"Score (0/1/2)": "c2", "Code": "indicator", "Provider": "provider"})
    c2 = c2.dropna(subset=["c2"])
    if c2.empty:
        sys.exit("This sheet has no scores yet (column 'Score (0/1/2)' is empty).")
    c2["c2"] = c2["c2"].astype(int)
    c2["c1"] = [C[p][k][0] for p, k in zip(c2.provider, c2.indicator)]
    print(f"Double-coded: {c2.provider.nunique()} providers, {len(c2)} cells\n")
    print("Overall:", report(c2.c1, c2.c2))
    rows = []
    for k in IND:
        s = c2[c2.indicator == k]
        if len(s): rows.append(dict(indicator=k, **report(s.c1, s.c2)))
    per = pd.DataFrame(rows); print("\nPer indicator (alpha is NaN when both coders used only one score):")
    print(per.to_string(index=False))
    dis = c2[c2.c1 != c2.c2][["provider", "indicator", "c1", "c2", "Evidence (exact phrase)", "Notes / doubts"]].copy()
    dis["c1_evidence"] = [C[p][k][1] for p, k in zip(dis.provider, dis.indicator)]
    dis["agreed_score"] = ""; dis["resolution_note"] = ""
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with pd.ExcelWriter(os.path.join(HERE, "output", "disagreements.xlsx")) as xw:
        dis.to_excel(xw, sheet_name="disagreements", index=False)
        per.to_excel(xw, sheet_name="per_indicator", index=False)
    print(f"\n{len(dis)} disagreements written to output/disagreements.xlsx")
