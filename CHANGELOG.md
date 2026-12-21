# Changelog

## v1.2.0 (21 Dec 2026)
### Double coding and reconciliation
- Second coder (Michael) independently coded all 14 providers x 14 indicators (196 cells).
- Agreement: 89.8% of cells; Krippendorff's alpha (ordinal) = 0.90; Gwet's AC1 = 0.85.
- 20 disagreements resolved by discussion; 17 in favour of the stricter reading of the codebook.
- coding.py now holds the FINAL agreed scores; coder 1's pre-reconciliation scores are in coding_coder1.py,
  which 05_reliability.py uses so that the reliability figures can be reproduced.
- New decision rules: general removal statements = C2 1; general AI-disclosure duties = D3 1;
  impersonation/likeness rules = A3 1 at most; model-specific clauses and consent warranties count.

### Results with agreed scores
Mean WIPI 10.79 / 28. H1 (A2 > A3) supported, p = .021. H2 supported (0/14 name religious clothing).
H3 (differences by category) not supported, p = .14. H4 supported, p = .003. EA1 p = .027.

## v1.1.0 (18 Dec 2026)
### Coding (coding.py)
Scores revised after checking evidence against the policy texts:
- OpenAI C4: 1 -> 0 (no statement that reports are reviewed or that reporters are informed; own-account appeals do not count)
- Mistral AI A2: 1 -> 0 ("glorifies sexual harassment" is not a ban on sexual or explicit content)
- Mistral AI A1: 0 -> 1 ("privacy or personality rights" of third parties)
- Midjourney A3: 2 -> 1 (Editor rule on manipulating images of real people is harm-conditioned, not consent-based)

Resulting mean WIPI: 10.50 / 28 (37.5%); previously 10.64.

### Scripts
- All scripts run without arguments (PyCharm Run button) and read/write text as UTF-8 (fixes UnicodeDecodeError on Windows).
- 01_extract_snapshots.py: defaults to ./genai-contrib-versions and the two article commits.
- 02_evidence_search.py: searches all providers by default, saves output/evidence_<snap>.txt, wider A-group keywords (pornography, privacy/publicity/personality rights, defamation, image manipulation) without matching "Privacy Policy" boilerplate.
- 02_grep_context.py: asks for provider and search term when run without arguments.
- 04_analysis.py: finds the FMTI Dec2025 folder automatically.
- 05_reliability.py (new): Krippendorff's alpha (ordinal), Gwet's AC1 and % agreement between coder 1 (coding.py) and a returned coder-2 sheet; writes output/disagreements.xlsx.
- README: Windows note for the FMTI clone (one file name contains ':').

## v1.0.0 (17 Dec 2026)
First release: provisional single-coder scores for 14 providers.
