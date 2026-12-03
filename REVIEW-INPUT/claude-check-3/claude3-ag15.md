VERDICT: PASS WITH NITS

Must-fix:
None.

All three earlier round-3 must-fixes (claude2-ag15.md) are fixed, and the fixes add no new overreach:
- Round-3 MF1 (W2, Bhatt–Becker quote location): fixed. The draft now cites §4.5, printed p. 8, "just before the Conclusion", for "may not completely rule out the claim due to the exact replica uncertainties". It gives the Conclusion's own wording separately: "is ruled out by an order of magnitude, but … should be re-checked with a higher resolution". Both match the live PDF word for word.
- Round-3 MF2 (W2, wording attributed to the abstract): fixed. The abstract is now credited only with "down to +/-0.3mg" (verbatim). The Conclusion is credited with "accuracy of +/-0.3 mg with a precision of +/-0.1 mg" (verbatim, printed p. 8).
- Round-3 MF3 (line 3 status): fixed. The status line now records the first-pass FAIL, the r3 fixes, and the round-2 and Codex re-checks.
- The earlier R3-1 to R3-4 items stay resolved.

What I checked from scratch this pass. I fetched all three tu-dresden.de PDFs today (HTTP 200) and read every page as a rendered image:
- **W1:** All five quotes match verbatim:
  - abstract: "In the 1970s, Henry W. Wallace…"
  - abstract: "The assembly weights around 150 kg… 28,000 RPM as in the Wallace patents."
  - abstract: "We did find an anomaly…"
  - Conclusion, p. 11: "it could be shown that vibrations…"
  - Conclusion, p. 11: "(however, our detector was not spinning)"
  
  The printed author order is Boy, Lőrincz, Tajmar. Page 8 has the sentence "both generator and detector flywheel spinning … was not possible to realize". The reference list gives US 3,626,605 (1971), 3,626,606 (1971) and 3,823,570 (1974, Heat Pump). Crossref gives the 51st AIAA/SAE/ASEE JPC, Orlando FL, author order Tajmar; Lörincz; Boy.
- **W2:** All quotes match:
  - the PDF header reads "Journal of Electrostatics 107 (2020) 103477", and the title is exact
  - the two abstract quotes
  - the Porcelli/Filho/Minotti sentence in the Conclusion
  - the 3σ sentence at the end of §3, printed p. 6
  - the 0.1 mg resolution in §3
  - Ivanov: "ruled out by one order of magnitude, however this is quite close to our resolution"
  - the 2.1 kV discharge in §4.5
  
  Crossref confirms DOI 10.1016/j.elstat.2020.103477, vol. 107, article 103477.
- **W3:** The "10⁻⁶ level" sentence, the 3σ limit "< 1.8 × 10⁻⁸" for Cu, Pt and Al₂O₃ to "above 1000°C", and the abstract's "more than two orders" all match. The Conclusion on PDF p. 5 matches: γ_all < 1.8 × 10⁻⁸ at 3σ, up to 1065 °C, and the Dmitriev [6–8] / Liangzao [9] sentence is verbatim. Eq. (2) defines γ = Δm/(m₀ΔT). Table 1 gives Dmitriev 1–10×10⁻⁶, Liangzao ≈1×10⁻⁶, and this work <1.8×10⁻⁸ over 33–1060 °C. Table 2 shows the Pt run with Tmax 1065. Crossref gives Measurement 172, 108917, published-print 2021-02, which confirms "February 2021".
- **Arithmetic [I]:** 10⁻⁶ / 1.8×10⁻⁸ = 55.6, and log₁₀ 55.6 = 1.745, so "1.74" is correct. "More than two orders" holds only for values above 1.8×10⁻⁶. This is correct and fairly stated.
- **Overreach:** None found. The W1 verdict is limited to "this partial replication". The W2 verdict is limited to the tested configurations, up to 10 kV, at ±0.3 mg (3σ). The W3 register explicitly does not rule out the whole class of temperature dependence.

Nits:
1. Line 4: "Check 3 could not reopen these live…" is out of date. Check 3 round 2 and this pass both fetched all three PDFs live and confirmed every quote, so the claims no longer rest on a single reader. The line should say that.
2. Line 4: "(folder root; CHECK-1.txt`)" is still garbled and has a stray backtick. This was flagged last round and is not fixed.
3. W3, line 30: the Table 1 column header is |γ| [1/K] (absolute value), not "γ [1/K]". Flagged last round, not fixed.
4. W1, line 14: Crossref spells the name "Lörincz" (ö), but the draft gives "Lőrincz" when it reports the Crossref author list. Not fixed from last round.
5. W1, line 8: Crossref has no article-number field, so "paper 4081" comes from the DOI suffix (10.2514/6.2015-4081). "Per Crossref" would be more accurate as "per DOI". I did not verify "PDF created 22 Jul 2015"; Crossref's online date is 23 Jul 2015.
6. W2, line 23: "for the tested configurations" would be tighter as "for the non-discharge configurations", because the leakage test involved a 2.1 kV discharge. Line 22 already gives this caveat.
7. FIXES-r2.md has no section recording the fixes made after Claude check 3 round 2, although line 3 of the draft says they exist. Also, FIXES-r2.md line 6 ("No new quotes or numbers") still contradicts its line 13.
8. W2 DOI: the DOI is not printed on the author PDF. It is confirmed by Crossref, so this is fine, but the [U-J] tag description ("journal ref printed on the PDF") covers only the citation line.

Could not open:
- The Elsevier journal pages for W2 and W3 (the draft marks them [NF]), so I did not compare the journal-version wording. Crossref metadata was opened and matches.
- The Wallace patents and the Dmitriev and Liangzao papers ([NF] in the draft).
- I did not re-fetch the Breakthrough Propulsion Physics listing page. The three PDF URLs on it were all fetched directly and returned 200.
