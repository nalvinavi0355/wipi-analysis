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

# 1. Extract the 14 providers' ToS / AUP / Community Guidelines into data/snap_pre and data/snap_post
python 01_extract_snapshots.py genai-contrib-versions 2fed4c21 f6b9719f

# 2. Search for evidence to support manual coding
python 02_evidence_search.py snap_post "OpenAI|Google" A,C
python 02_grep_context.py snap_post OpenAI "likeness|consent" 8

# 3. Scores are recorded by hand in coding.py (0/1/2 plus an evidence phrase)

# 4. Run the analysis (writes to output/)
python 04_analysis.py fmti/Dec2025
```

## Files
| File | Content |
|---|---|
| `data/providers.json` | The 14 providers, their archive folders, and category |
| `coding.py` | Scores for the 14 indicators (A1–E1), POST and PRE |
| `04_analysis.py` | WIPI, H1–H4 (Wilcoxon, Wilson CI, Kruskal–Wallis + Dunn/Holm), EA1, EA2, heatmap |

## Note
The scores in `coding.py` are a **provisional first-pass coding** from a single coder. Reliability with a second coder (Krippendorff's α) is still to be added.
