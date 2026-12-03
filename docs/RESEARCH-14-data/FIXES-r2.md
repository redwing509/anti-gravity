# FIXES-r2 — RESEARCH-14 (Codex check 2 → applied 3 Dec 2026)
1. D4 limits separated by condition, confirmed by controller from saved PDF text (src/null-impulse.txt lines ~916-920): 100 ug at 6.5 kA / 2.2 kV / 484 J / ~150 us; 48 ug at 4.3 kA / 1.3 kV / 1402.7 J / ~2 ms. Register line corrected accordingly.
2. "lower limit" described as sensitivity / upper bound on detectable acceleration under stated conditions.
3. Poher ratio: 41.11 mg = 856x of 48 ug and 411x of 100 ug; different-condition comparison stated.
4. Acoustic/EMP attribution qualified as the authors' own explanation.
5. Venues added for D2 (JPC 2015 Orlando, paper 4080), D3 (JPC 2016 Salt Lake City, 4919), D4 (4988) from Crossref via Codex.
6. D5 (Hathaway) remains metadata only / NOT OPENED, wording tightened.
No new quotes or numbers.

## Round 3 (after Claude check 3, first pass: FAIL, 4 must-fix; all quotes/numbers/venues confirmed) — 3 Dec 2026
1. Mechanical impulse attribution corrected: spark erosion -> LN2 vaporisation -> gas-expansion impulse (D4 p.13, controller verified in src/null-impulse.txt); EMP is for other groups' sensor signals.
2. D5: "main independent null replication" removed; D2's second-hand account added (400 rpm, 50x sensitivity, 'inconclusive'); the unverified 550 rpm snippet superseded.
3. "balance read-out artefacts" -> sensor/accelerometer read-out artefacts (D4 used piezo accelerometer).
4. Electret verdict narrowed to "not supported by D3" with material difference (waxes vs Kita's trichlorobenzene) and drift level.
Nits: date line, D1-D4 vs D5 hosting scope, "same drift" -> "similar trends and magnitude".
New numbers: 400 rpm, 50x (from D2 p.1, opened).

## Round 4 (cloud-agent nits, wording only) — 3 Dec 2026
D3: recorded that the introduction quotes a 140 mg Kita figure and the conclusion says "up to 140 g"; the two figures in this source differ by three orders. No choice between them, no new claim.
