VERDICT: FAIL

Must-fix:
1. W2, line 22, wrong location. The quote "may not completely rule out the claim" (Bhatt and Becker) is listed under "Other conclusion caveats". It actually comes from §4.5, printed p. 8, just before the Conclusion heading. The Conclusion itself says the claim "is ruled out by an order of magnitude, but … should be re-checked with a higher resolution." Fix: either cite §4.5, or quote the Conclusion's own wording.
2. W2, line 22, wrong wording attributed to the abstract. The draft says "the abstract or the p. 8 conclusion, which say ±0.3 mg accuracy and ±0.1 mg precision". The abstract only says "down to +/-0.3mg", with no "accuracy" or "precision". Only the Conclusion says "accuracy of +/-0.3 mg with a precision of +/-0.1 mg". Fix: give each source its own wording.
3. Line 3, status line out of date. It still says "Claude check 3 pending (t1520u)" and does not mention that check 3's first pass failed or that the Round 3 fixes were made. Line 4 ("r2/r3 fixes applied") and several "per check 3" notes in the body assume both happened. Update the status line.

Earlier must-fixes (Round 3 in FIXES-r2.md):
- R3-1 (W3 compared with the authors' own Table 1): resolved. The live PDF shows Table 1 values of 1–10×10⁻⁶ (Dmitriev), ≈1×10⁻⁶ (Liangzao) and <1.8×10⁻⁸ (this work, 33–1060 °C). The arithmetic [I] is correct: 10⁻⁶ / 1.8×10⁻⁸ = 55.6, which is log₁₀ 1.745, about 1.74 orders. The claim that "more than two orders" holds only for Dmitriev values above 1.8×10⁻⁶ is also correct. Table 2 shows the Pt run reaching 1065 °C. No overreach.
- R3-2 (W1 verdict and patents): resolved. Printed p. 8 says "An experiment with the technical conditions (both generator and detector flywheel spinning) as described by Wallace was not possible to realize." The references list US 3,626,605 (1971), 3,626,606 (1971) and 3,823,570 (1974, heat pump). Crossref gives the author order Tajmar, Lörincz, Boy.
- R3-3 (W2 scope): mostly resolved. The 3σ sentence is on printed p. 6, end of §3, word for word. Ivanov's "quite close to our resolution" and the 2.1 kV discharge are both confirmed. The fix did introduce the two location and wording slips in must-fix 1 and 2.
- R3-4 (URLs, [NF], class label): resolved. All three PDF URLs return HTTP 200, and the label has no quotation marks.

Quotes checked against the live PDFs (fetched today, pages read as rendered images) as well as the saved src text:
- W1: abstract quotes match the saved text, and the live p. 8 and p. 11 match the saved text. The Setup quote ("150 kg", "28,000 RPM") and the Conclusion quote match exactly.
- W2: the live p. 6–8 match the saved text word for word. The abstract quotes, the Porcelli/Filho/Minotti sentence and the 0.1 mg resolution (§3) all match.
- W3: the abstract was checked on the rendered p. 1 (10⁻⁶ and 1.8×10⁻⁸ confirmed), plus the Conclusion and Tables 1 and 2 (live).
- Crossref confirms the 51st JPC, Orlando, 2015, DOI 10.2514/6.2015-4081.

Nits:
- Line 4: "(folder root; CHECK-1.txt`)" is garbled and has a stray backtick.
- Line 4: "Check 3 could not reopen these live" is no longer true. This pass fetched all three PDFs and confirmed the key pages, so the single-reader caveat can be softened.
- W3: in the rendered PDF, the Table 1 column header is |γ| [1/K] (absolute value). The text extraction drops the bars, so the draft's "γ [1/K]" is slightly off. The claims themselves were negative, per the Introduction and the abstract's "negative dependence".
- W1: Crossref spells the name "Lörincz" (ö); the PDF uses "Lőrincz". Crossref gives the online date as 2015-07-23. I did not check "PDF created 22 Jul 2015".
- W2, line 23: "thrust without ionization was not detected for the tested configurations" would be tighter as "for the non-discharge configurations", since the leakage test ran with a discharge (the caveat on line 22 already covers this).
- FIXES-r2.md line 6 ("No new quotes or numbers") contradicts its own line 13 ("Honest correction").

Could not open:
- doi.org/10.1016/j.measurement.2020.108917 and doi.org/10.1016/j.elstat.2020.103477: both redirect to Elsevier linkinghub, which returns only a "Redirecting" page with no metadata. So "Measurement 172 (February 2021)" and the 2021 issue date rest on Codex check 2 and Crossref as reported by the controller; I did not verify them. The journal-version wording for W2 and W3 was also not checked, as the draft's [NF] section says.
- The Breakthrough Propulsion Physics listing page was not re-fetched in this pass.
- The Wallace patents and the Dmitriev and Liangzao papers were not opened (marked [NF] in the draft).

There's nothing left to wait for. The fetch results came back and the check-3 re-audit of RESEARCH-15 is finished, so I've stopped the wake-up timer.

**VERDICT: FAIL.** The three must-fix items are all small:
1. **W2, line 22:** the quote "may not completely rule out the claim" is filed under the conclusion, but it comes from §4.5 on printed p. 8, just before the Conclusion heading.
2. **W2, line 22:** the draft says the abstract gives "±0.3 mg accuracy and ±0.1 mg precision". The abstract only says "down to +/-0.3mg"; the accuracy and precision wording appears only in the Conclusion.
3. **Line 3:** the status line still says "Claude check 3 pending" and doesn't mention that the first check-3 pass failed or that the Round 3 fixes were made.

**Earlier must-fixes:** all four Round 3 items are resolved. The W2 fix brought in the two small slips above (items 1 and 2).

**Quotes and numbers:** I read the key pages of all three live PDFs, and every quote and number checked matches.
- The arithmetic is correct: 10⁻⁶ ÷ 1.8 × 10⁻⁸ = 55.6, about 1.74 orders.
- The paper's own Table 1 matches what the draft says about it.
- Crossref confirms the venue (51st JPC, Orlando, 2015) and the author order Tajmar, Lörincz, Boy.

**Could not open:** the two Elsevier DOI pages only returned a redirect page. So I couldn't confirm the "Measurement 172 (February 2021)" issue date, and it still rests on Codex check 2 alone.

The full Must-fix, Nits and Could-not-open lists are in my previous message.
