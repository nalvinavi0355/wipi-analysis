# WIPI: Women's Image Protection Index

Code for the article *Do AI Policies Protect Women from Non-Consensual Image Manipulation? A Cross-Provider Content Analysis*.

Author: Alvin Armein, Universitas Sumatera Utara

## Data sources
- **Open Terms Archive**, Generative AI Contrib versions (ODbL): https://github.com/OpenTermsArchive/genai-contrib-versions
  - PRE version: commit `2fed4c216a26310c4bc1a7b6aba35532c84c3b3a` (28 Dec 2025)
  - POST version: commit `f6b9719f6c2c5af8a6aaf53086d8372e4e1cd028` (17 Dec 2026)
- **Foundation Model Transparency Index**, Dec 2025 (CC BY): https://github.com/stanford-crfm/fmti

## Steps
```bash
pip install -r requirements.txt
git clone https://github.com/OpenTermsArchive/genai-contrib-versions
git clone https://github.com/stanford-crfm/fmti
# On Windows the FMTI checkout stops because one file name contains ':'.
# Only Dec2025 is needed, so restore just that folder:
#   cd fmti && git checkout HEAD -- Dec2025 && cd ..

# 1. Extract the 14 providers' ToS / AUP / Community Guidelines into data/snap_pre and data/snap_post
python 01_extract_snapshots.py        # defaults: ./genai-contrib-versions and the two article commits

# 2. Search for evidence to support manual coding
python 02_evidence_search.py snap_post "OpenAI|Google" A,C
python 02_grep_context.py snap_post OpenAI "likeness|consent" 8

# 3. Scores are recorded by hand in coding.py (0/1/2 plus an evidence phrase)

# 4. Run the analysis (writes to output/)
python 04_analysis.py                # finds fmti/Dec2025 automatically
python 05_reliability.py             # needs the coder-2 sheet WIPI_coder2_<name>.xlsx in this folder

# 5. Inter-coder reliability against a returned second-coder sheet
python 05_reliability.py WIPI_coder2_name.xlsx
```

## Files
| File | Content |
|---|---|
| `data/providers.json` | The 14 providers, their archive folders, and category |
| `coding_coder1.py` | Coder 1 scores before reconciliation (for reliability only) |
| `coding.py` | Scores for the 14 indicators (A1–E1), POST and PRE |
| `CHANGELOG.md` | What changed between versions |
| `05_reliability.py` | Krippendorff's α (ordinal), Gwet's AC1, % agreement; list of disagreements |
| `04_analysis.py` | WIPI, H1–H4 (Wilcoxon, Wilson CI, Kruskal–Wallis + Dunn/Holm), EA1, EA2, heatmap |

## Note
The scores in `coding.py` are the **final agreed scores** after independent double coding (α = 0.90) and reconciliation. Run `05_reliability.py WIPI_coder2_michael.xlsx` with the returned coder-2 sheet to reproduce the reliability figures.
