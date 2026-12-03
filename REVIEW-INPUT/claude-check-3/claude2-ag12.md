The saved src files agree with every G-section quote in the draft. Still waiting on the arXiv fetch for E1 and E2.

VERDICT: PASS WITH NITS

The quotes, numbers and journal references I could reach all match. I could not open G1, G1b or G2, and the draft's single-reader warning for them is accurate and honest. All four must-fix items from the earlier pass are resolved, and the fixes add no new overreach. What's left is status lines and file references that are out of date.

Must-fix:
None.

Re-audit of the previous must-fixes:
1. Units in the Net paragraph: resolved. MICROSCOPE is given as η (dimensionless), and Eöt-Wash as an acceleration in m/s² plus its own η. The η value "eta=(0.3+/-1.8)x10^-13" is in the arXiv:0712.0607 abstract.
2. Majorana's historic positive values (via Caputo) are now acknowledged. The "no opened source reports shielding" wording is gone.
3. Where the units and the λ-versus-h symbol come from is now stated, and the Caputo-versus-Eckhardt factor of 2 is flagged.
4. "Three sources", the 403 wording, "Eckhard [sic]" and "main systematic-error source" are all corrected.

What I checked:
- E1, MICROSCOPE, Touboul et al., PRL 129, 121102 (2022), arXiv:2209.15487. The title, journal reference and DOI match. The abstract's η(Ti,Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵ at 1σ and "We found no violation of the WEP" match. In the arXiv HTML full text, the reference-instrument sentence η(Pt,Pt) = [0.0 ± 1.1 (stat) ± 2.3 (syst)] × 10⁻¹⁵ and "Temperature variations are the main source of systematic errors." are both present; the only differences are spacing.
- E2, Eöt-Wash, Schlamminger et al., PRL 100, 041101 (2008), arXiv:0712.0607. The authors, journal reference and DOI match. All quoted abstract strings match: Δa = (0.6 ± 3.1) × 10⁻¹⁵ m/s², "improves limits … from 1 m to infinity by an order of magnitude", "< 8.8x10^-15 m/s^2 with 95% confidence", and η = (0.3 ± 1.8) × 10⁻¹³.
- Arithmetic marked [I]:
  - Majorana ratio: 2 × 10⁻¹² / 1.0 × 10⁻²¹ = 2 × 10⁹ (9.30 orders), and 7 × 10⁻¹² / 1.0 × 10⁻²¹ = 7 × 10⁹ (9.85 orders). Correct.
  - Podkletnov: 6 × 0.6 = 3.6 g/cm². 0.0005/3.6 = 1.39 × 10⁻⁴ and 0.003/3.6 = 8.33 × 10⁻⁴ cm²/g, which is 17.14–17.92 orders above 1.0 × 10⁻²¹. Correct. The exponential form, −ln(1−f), is indeed almost the same at these f.
  - "About two orders weaker": 1.8 × 10⁻¹³ against about 2.7 × 10⁻¹⁵ combined is roughly ×67, or 1.8 orders. Acceptable.
- G1, G1b, G2: every quote in the draft matches the controller's saved files (caputo-, eckhardt- and unni-webfetch.txt, and webfetch-reopen-20261203.txt). That includes the 12 Feb 2001 date and the 2002 year in Caputo's reference list. Matching saved text is not independent proof, as you noted.
- Overreach: the claims are narrowed properly. They say "for the named pairs under stated confidence levels and force models", treat the Podkletnov figure as conditional and the claimant document as not opened, separate the Majorana bound from the superconducting-mechanism reading, and note the Hayasaka spin caveat.

Nits:
1. Line 3: the status line still says "Codex check 2 … fixes applied … Claude check 3 pending". It doesn't mention the first Claude pass (FAIL) or the Round 3 revisions, but line 26 already reports what Claude check 3 found. Update it to something like "r3, Claude check 3 re-audit".
2. Line 4: "Date: 30 Nov 2026" doesn't match the 3 Dec 2026 re-open and revisions described in the body. Add a revised date.
3. Line 4: "saved text in `src/` (`CHECK-1.txt`)" is wrong: `CHECK-1.txt` is in the unit folder, not in `src/`. Line 4 also points to `src/*-webfetch.txt`, while line 26 points to `src/webfetch-reopen-20261203.txt`. Name both sets of files consistently.
4. Line 26: "the quoted wording matched" overstates the 3 Dec re-open file slightly. That file doesn't contain the G2 "We present arguments…" sentence or the G2 title; those exist only in the 30 Nov unni-webfetch.txt. Say which date verified which quote.
5. Line 44: "9.3–9.8 orders": the upper end is 9.85, so write "9.3–9.85" or "~9.3–9.9" to be exact.
6. Line 9: "the best opened measurements" is an unsupported ranking. "the opened measurements" is safer.
7. Line 48: calling the Pt/Pt result an η "for Pt/Pt" alongside Ti/Pt treats it like a test pair. It is the control (reference) instrument, a systematics check rather than a WEP test of different materials. Consider labelling it as the control.

Could not open (this pass):
- IAS Caputo full text (https://www.ias.ac.in/article/fulltext/joaa/027/04/0439-0441): HTTP 403.
- APS Eckhardt abstract (PRD 42, 2144): HTTP 403.
- APS Unnikrishnan et al. abstract (PRD 63, 062002): HTTP 403.
- IIAP record (prints.iiap.res.in/handle/2248/3145): TLS certificate error.
- ADS fallbacks for both PRD papers: HTTP 202 with an empty body.
- arXiv 2209.15487 PDF: binary not extracted. I checked the arXiv HTML v1 instead and it was sufficient.

So every quote and number in G1, G1b and G2 still rests on one reader: the controller's WebFetch, as saved in `src/`. That includes Caputo's λ values of 7 × 10⁻¹², 2 × 10⁻¹², 2 × 10⁻¹⁷ and 2 × 10⁻²¹, the 11,000 minutes, Eckhardt's h ≤ 1.0 × 10⁻²¹ g⁻¹ cm², the 12 Feb 2001 date, and the G2 abstract sentences. Neither Codex nor Claude reproduced them. The Majorana ratio and the Podkletnov comparison depend on those values.
