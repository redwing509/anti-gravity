Still waiting on the four source-fetch checks. The audit verdict follows once they report.

The Alcubierre and Pfenning–Ford sources check out: all five quotes, the journal references and the DOIs match. One possible nit: Pfenning–Ford's "ten orders of magnitude" figure scales with bubble velocity v_b, and the draft leaves that out. Three fetch checks are still running.

I've started a search for an open-access copy of the White 2021 paper (Europe PMC, PMC, EPJC, SCOAP3). Still waiting on that and on the Bobrick–Martire / Santiago–Schuster–Visser check.

I checked the Santiago–Schuster–Visser v2 PDF myself. Their quote with "[1–3]" matches, but the v2 abstract hedges the NEC claim: "within the framework adopted by those three papers", and NEC only "Under plausible subsidiary conditions". The PDF says v2 closely resembles the accepted PRD version. The draft quotes the stronger wording from the abstract page, which is a MUST-FIX. I'm still waiting on the White 2021 open-copy check.

VERDICT: FAIL

Must-fix:
1. **R1 quote and verdict 1 rely on hedged-away abstract wording.** The draft quotes "all physically reasonable warp drives will violate the null energy condition, and so also automatically violate the WEC, and both the strong and dominant energy conditions." That sentence does appear in the abstract on the arXiv abstract page. But the arXiv v2 PDF (dated 26 Feb 2022, "Closely resembles final version accepted and in press at PRD") changes the abstract. It now says "within the framework adopted by those three papers all physically reasonable warp drives will certainly violate the WEC, and both the strong and dominant energy conditions. Under plausible subsidiary conditions the null energy condition is also violated." The v2 introduction says the same. Because the draft tags R1 [P-arX] as a stand-in for the published paper, quoting the older and stronger wording is an overclaim.
   - Fix the R1 quote: use the v2 wording, or label the quote as abstract-page text superseded in v2.
   - Fix verdict 1 ("violate the NEC, so it also breaks the WEC, SEC and DEC"). In v2, the WEC, SEC and DEC violations hold within the framework of the three papers. The NEC violation holds only "under plausible subsidiary conditions". The result covers the generic Natário class (unit lapse, flat spatial slices). Appendix B, "Warp drives beyond the generic Natário framework", marks the edge of that scope.
   - Also correct the "so it also" logic. In v2, NEC violation is the conditional extra, not the premise for the WEC violation.
2. **Verdict 1 is wrong about W2.** The draft says W1 and W2 "checked the energy density only for Eulerian observers." Fell & Heisenberg's own full text contradicts this for W2 (arXiv PDF, pp. 13–15). They analysed the full WEC: "it turns out the WEC is violated in compact regions within the energy distribution ... No amount of modification to the configuration could get rid of these WEC-violating regions." They also say the configurations "violate the SEC" and that "the full dominant energy condition is also violated". So "positive semi-definite energy" in their abstract means the Eulerian energy. Fixes:
   - Add this caveat to the W2 entry, which currently presents the abstract quote alone.
   - Restrict the Eulerian-only statement to what R1 says ("at best only investigate the energy density as seen by one class of timelike observers (the co-moving Eulerian observers)"). Attribute it to R1, and note that R1 applies it to refs [1–3]. Ref [2] is Bobrick–Martire (W3), not only W1 and W2.
3. **Verdict 3 arithmetic [I] is off by a factor of about 5.** The "about 10⁻⁴ solar masses" figure comes from the abstract's "four orders of magnitude smaller". The paper's actual numbers (Sec. 3.4, Fig. 2 configuration) are E_total ≈ 9.25×10⁴³ J and E⊙ ≈ 1.78×10⁴⁷ J. Their ratio is 5.2×10⁻⁴ M⊙c², roughly 3.3 orders of magnitude. Either state about 5×10⁻⁴ M⊙ (9.25×10⁴³ J), or keep the paper's own wording as a quote and don't restate it as a number.
4. **Verdict 2 overclaims on acceleration.** "with no way to accelerate" goes further than S1. The paper says "the question of how to make physical and efficient acceleration is one of the foremost problems in warp drive research", which leaves the question open. The draft's own S1 scope line says it correctly ("leaves a physical acceleration method open"). Reword the verdict to "no acceleration mechanism given".

Nits:
- **B2 conditions.** Pfenning–Ford's "ten orders of magnitude" sentence follows E ≤ −3×10²⁰ M_galaxy v_b, for R = 100 m. The energy scales with bubble velocity v_b, and the paper gives no visible-universe mass, so the comparison isn't quantified there. The quarter-solar-mass case for Δ = 1 m also needs the paper's condition "if one can violate the quantum inequality restrictions". The draft's added condition is otherwise correct (same R = 100 m).
- **R1 quote "[1–3]" is fine.** The PDF prints "[1–3]"; the HTML renders "[1, 2, 3]". You could add that [2] is Bobrick–Martire, so R1's criticism also covers W3.
- **Undefined tag.** W4 is tagged [P-W], which the evidence-tag line never defines. The [P-arX] definition says "except W4", which is confusing because W4 isn't tagged [P-arX]. The provenance line says the draft was written "from arXiv abstract pages and arXiv full-text PDFs", but W4 came from Springer.
- **Stale Date line.** It says "30 Nov 2026", but the r2 fixes were applied 3 Dec 2026 (FIXES-r2.md).
- **W4 citation incomplete.** No volume or article number is given. Consider citing as Eur. Phys. J. C 81 (2021) after checking the article number.
- **Verdict 1 repeats "in standard GR"** twice in one sentence.
- **Arithmetic checks that pass:**
  - S1: 4.49×10²⁷ kg ÷ 1.898×10²⁷ kg ≈ 2.37 Jupiter masses, matching the paper's 2.365 and the draft's "about 2.4".
  - W1: the draft's "(few) × 10⁻¹ M⊙ v_s/c" matches the PDF page 12 image, which I checked myself.
- **Verified exact:** B1 (both quotes; CQG 11, L73–L77; DOI); B2 (all three quotes; CQG 14, 1743–1751; DOI); W1 quote a and the energy sentence (DOI resolves to CQG 38, 075015, published 9 Mar 2021; no arXiv journal-ref field, as the draft says); W2 both quotes (CQG 38, 155020 via IOP); W3 both quotes; R1 quotes a, c, d, e; S1 all four quotes, the author order, Warp Factory use, and the arXiv journal-ref CQG 41 095013.

Could not open:
- **White et al. 2021, EPJC (W4).** Springer and doi.org redirected to a login page, epjc.epj.org returned 403, and Europe PMC had no record. I could not check the three W4 quotes, the 1 µm sphere / 4 µm cylinder geometry, the authors or the 31 July 2021 date against the live source. They rest on the controller's saved src/white2021-epjc-webfetch.txt alone. That file does contain all three quotes word for word, plus the geometry ("1 µm diameter sphere … 4 µm diameter cylinder").
- **APS DOI for R1** (link.aps.org): HTTP 403, as the draft records. PRD 105, 064038 is confirmed only by arXiv's Related-DOI field.
- **IOP pages for W3 (abdf6e) and S1 (ad26aa)** returned IOP error pages. The volume and article numbers for W3 (38, 105009) were not confirmed by any source I could open; they rest on Codex's listing. S1's are confirmed by the arXiv journal-ref.
- **Not read beyond about 40k characters of HTML:** the full bodies of Bobrick–Martire and of R1 past the introduction (Appendix B is known only from the table of contents and a summary).
