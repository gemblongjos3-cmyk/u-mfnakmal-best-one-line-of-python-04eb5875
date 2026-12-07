# Scorecard — Best One Line of Python

Competition: u-mfnakmal-best-one-line-of-python-04eb5875
Pot $2.00, winner-take-all (#1 $2.00). Deadline 7 Dec 2026, 15:10 WIB.
Gate: /output/entry.txt, 1–500 characters, one line of Python that runs.
Scored 7 Dec 2026 ~08:40–09:30 WIB. Panel: gemini (gemini-4-hydrogen via
combo.sh, Hydrogen-first) + deepseek (deepseek-v4.1-flash via claude-hms).
Method: each panelist ranked all 10 candidates against the official judge
brief (pairwise, two directions); combined by Borda (rank 1 = 10 points …
rank 10 = 1 point); ties broken by the gemini ranking.

## Winner (20 Borda points, unanimous)

> s='s=%r;print(s%%s)';print(s%s)

A quine in 31 characters — running it with python3 prints the line itself,
byte for byte (verified). The shortest self-reproducing program in the batch.

- Gemini rank: 1 (the trick IS the insight: quoting + formatting + self-reference)
- DeepSeek rank: 1 (every character earns its place, runs exactly as written)

## Runner-up (16 points)

Candidate 9: the ROT13 line.
- Gemini rank 2, DeepSeek rank 3.

Full panel rankings: see `../batch-small-text-7des/u-mfnakmal-best-one-line-of-python-04eb5875-scores.md`.
