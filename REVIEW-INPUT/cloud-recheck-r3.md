# Independent recheck of AG10–15 (substituting for the queued Codex round)

Reviewer: cloud agent, standing in for the Codex recheck that had not run when `review/ag10-15-r3` was pushed. Date of this pass: 3 Dec 2026. The drafts were not edited. No pull request was opened.

Method: each Codex check-2 NEEDS-FIX item in `REVIEW-INPUT/codex-check-2-SUMMARY.md` was compared with the current draft and with that unit's `docs/RESEARCH-*-data/FIXES-r2.md`. Quotations, numbers and locators were then checked against sources opened in this pass (arXiv HTML and PDF, Europe PMC full-text XML, Crossref, INSPIRE, APS abstract pages, the IAS Caputo PDF, Springer Nature open-access HTML for the two journal articles, the NASA NTRS files, the CERN Indico contribution page and slides PDF, and the TU Dresden author PDFs). Text extraction drops some superscripts; those were checked on a rendered page where the draft depends on them. A source this pass could not open is marked **NOT OPENED**. Nothing below is guessed from a blocked page.

Arithmetic was recomputed independently. Combined-error units assume the draft's independence assumption and are the controller's arithmetic, as the drafts already say.

## Verdicts

| Unit | Verdict | Must-fix |
|---|---|---|
| RESEARCH-10 | **PASS WITH NITS** | none |
| RESEARCH-11 | **PASS WITH NITS** | none |
| RESEARCH-12 | **PASS WITH NITS** | none |
| RESEARCH-03 slice 2 (AG13) | **PASS WITH NITS** | none |
| RESEARCH-14 | **PASS WITH NITS** | none |
| RESEARCH-15 | **PASS WITH NITS** | none |

Every Codex check-2 NEEDS-FIX item is resolved in the current wording. No remaining quotation, number, locator, arithmetic step or citation identity rose to a must-fix. Nits are listed under each unit.

---

## RESEARCH-10 · PASS WITH NITS

### Codex check-2 items

All resolved.

1. The "about 25%" shorthand is gone. The draft reports ±0.13 g (statistical + systematic) and ±0.16 g (simulation), quadrature √(0.13²+0.16²) = 0.206 g, 0.25/0.206 ≈ 1.2 combined-error units, 21% of 1 g and 27% of 0.75 g, with the independence assumption stated.
2. The T3 slides are limited to that presentation. Absence of a newer published gravity number is marked NOT VERIFIED.
3. The verdict excludes 1 g repulsion of antihydrogen by the Earth, and does not say what any cosmological model needs. F = −1 is described as inside the range T1 left open.
4. The priority claim is tagged [I] and limited to this project's files and to the sign-of-coupling question.

Recomputed: √0.0425 = 0.2062 g; 0.25/0.2062 = 1.21; 0.2062/0.75 = 0.275. The draft's 0.206 g, "about 1.2", 21% and 27% match.

### Sources opened

- arXiv:1103.4937 abstract. Both C1 quotations match, including "a mutual repulsion" and "This result supports cosmological models." DOI link on the page is 10.1209/0295-5075/94/20001. No journal-reference field on the abs page. **EPL publisher page NOT OPENED.**
- arXiv:1110.3054 abstract. The C2 quotation matches, including "negative active gravitational mass." The [I] summary (SN Ia distances, light-element abundances, CMB acoustic scale at the degree scale) matches the abstract's "concordance … Type Ia Supernovæ", "calculate the theoretical primordial abundances", and "the acoustic scale … naturally emerges at the degree scale". DOI 10.1051/0004-6361/201016103 is on the abs page. **A&A publisher page NOT OPENED** (Codex recorded HTTP 500).
- ALPHA 2013, Europe PMC full text PMC3644108 (Nature Communications 4, 1785). Abstract rejection ratios >75 and 110 match. The systematic-error paragraph matches, including statistics-only F < −12, worst-case F < −65, and "it is more conservative to only exclude F < −65." The same section states the upper exclusion F > 110. Licence is CC BY-NC-ND 3.0.
- ALPHA-g 2023, Europe PMC full text PMC10533407. Nature 621, pages 716–722; received 2023 May 6; published 27 September 2023; CC BY 4.0. The escape-curve sentence matches, including (0.75 ± 0.13 (statistical + systematic) ± 0.16 (simulation)) g and g = 9.81 m s⁻². The conclusion matches: probability 2.9 × 10⁻⁴ under no gravity, repulsive-simulation probability less than 10⁻¹⁵, and "Our results do not support cosmological models relying on repulsive matter–antimatter gravitation." The abstract's "theoretical consensus" sentence has reference 6 after "attracted" and references 7–10 after "matter". Reference 6 is Nieto and Goldman, Phys. Reports 205, 221–281 (1991). References 9 and 10 are Villata (EPL 94, 20001) and Benoit-Lévy and Chardin (A&A 537, A78). **nature.com NOT OPENED**; the Europe PMC XML is the full text.
- CERN slides PDF `ALPHA_spsc2026.pdf` (HTTP 200). "We can laser cool the trapped atoms to ~10mK in either machine" is on PDF p. 6. "Huge milestone for 2025: Laser Cooling in ALPHA-g" is on p. 16. The p. 25 heading is "ALPHA from 2026 onward – from the LOI 2025", and the four future-work lines match, including the check marks. The slides restate the 2023 result and list precision gravity as future work; they do not contain a newer published g. The Indico contribution page (HTTP 200) confirms the talk title "Status and plans of the ALPHA Experiment", speaker J. S. Hangst, 160th SPSC, 17 February 2026. **CERN press release and CDS 2931120 NOT OPENED.**

### Nits

1. The C2 [I] sentence says the authors "find" the CMB acoustic scale at the degree scale. The abstract says the scale "naturally emerges at the degree scale" and notes the open geometry. The factual claim is right; the verb is looser than the abstract.
2. Quadrature is the controller's combination of the two reported errors. The paper does not publish 0.206 g. The draft already says so.

---

## RESEARCH-11 · PASS WITH NITS

### Codex check-2 items

All resolved.

1. The [P-arX] tag now says journal identity comes from the DOI, and that the arXiv pages for W1, W2, W3 and R1 have no journal-reference field. That is what those abs pages show. W1's abs page also has no journal DOI, only the arXiv DataCite DOI. The journal DOI 10.1088/1361-6382/abe692 is real: Crossref returns Lentz, CQG 38, 075015 (2021), and R1's own reference [1] cites the same DOI.
2. The quarter-solar-mass sentence is tied to the same radius and a hypothetical 1 m wall.
3. The Lentz energy is described as a mass-equivalent that scales with v_s/c for that soliton.
4. R1 is limited to its class and assumptions. The APS DOI 403 is recorded.
5. S1 is a particular constant-velocity solution, with acceleration left open.
6. The energy-scale verdict treats the numbers as examples from specific models, not as bounds on the best designs. The old "about 10⁻⁴ M⊙" figure is replaced by the paper's own 9.25 × 10⁴³ J / 1.78 × 10⁴⁷ J = 5.2 × 10⁻⁴.

Recomputed: 9.25e43/1.78e47 = 5.20 × 10⁻⁴; log₁₀ = 3.28, so "about 3.3 orders" is right. The paper itself calls this ratio "four orders of magnitude smaller" both in the abstract and in Sec. 3.4.

### Sources opened

- arXiv abs pages for B1, B2, W1, W2, W3, R1 and S1. Every abstract quotation in the draft matches the page, except that the R1 abs page still displays the v1 sentence ("will violate the null energy condition, and so also automatically violate the WEC"). The draft says that, and relies on the v2 PDF instead. The abs page is v2 (last revised 25 Feb 2022) and its comments say this version "closely resembles the final version accepted and in press at PRD."
- arXiv PDFs: gr-qc/9702026, 2006.07125, 2104.06488, 2105.03079v2, 2405.02709.
  - B2, PDF p. 10: the "ten orders of magnitude" sentence follows E ≤ −3 × 10²⁰ M_galaxy v_b. The next sentence is "If one can violate the quantum inequality restrictions…", then the quarter-solar-mass sentence for "the same sized radius and ∆ = 1 meter."
  - W1, rendered PDF p. 12: E_tot ∼ (few) × 10⁻¹ M⊙ v_s/c for R = 100 m and w = 1 m. The solar symbol and the subscript are real; text extraction drops them, as the draft says.
  - W2: "the WEC is violated in compact regions within the energy distribution" is on printed p. 13. The SEC sentence and "the full dominant energy condition is also violated" are on printed p. 15. Sec. 3.4 (printed p. 16) has E_total ≈ 9.25 × 10⁴³ J and E⊙ ≈ 1.78 × 10⁴⁷ J, and then calls that ratio four orders of magnitude. The "pp. 13–15" range covers the three energy-condition sentences.
  - R1 v2 PDF: the hedged abstract matches word for word, including WEC/SEC/DEC "within the framework adopted by those three papers" and the NEC "under plausible subsidiary conditions." "only assert but do not prove the existence of one set of timelike observers, the co-moving Eulerian observers" is in that abstract. "Thus the claims made in references [1–3] are at best grossly incomplete, and in many key specific details, wrong" is in the introduction. "Lentz/Fell–Heisenberg zero-vorticity warp field [1, 3]" is in the body. The bibliography is [1] Lentz (W1), [2] Bobrick and Martire (W3), [3] Fell and Heisenberg (W2). Appendix B is "Warp drives beyond the generic Natário framework."
  - S1: the abstract quotes match. The shell line is "R1 = 10 m, R2 = 20 m, M = 4.49 × 10²⁷ kg (2.365 Jupiter masses)" on PDF p. 13. The acceleration sentence matches on PDF p. 28. "about 2.4 Jupiter masses" is a fair rounding of 2.365.
- Crossref confirmed the journal identities and DOIs for B1, B2, W1, W2, W3, R1 and S1. **Publisher full texts for those seven NOT OPENED.** The draft already limits itself to arXiv wording.
- W4, Springer open-access HTML for Eur. Phys. J. C, DOI 10.1140/epjc/s10052-021-09484-z. This pass opened it, so the three quotations no longer rest on the controller's WebFetch alone. Published 31 July 2021. Authors Harold White, Jerry Vera, Arum Han, Alexander R. Bruccoleri, Jonathan MacArthur. Crossref: volume 81, article 677. All three quotations match, including the §5 conclusion sentence about a chip-scale experiment. Fig. 10 is "a 1 µm diameter sphere suspended in the middle of a 4 µm diameter cylinder."

### Nits

1. The B2 quantum-inequality proviso and the v_b factor sit under the heading "Not opened", but B2 was opened and those sentences are on PDF p. 10. The quarter-solar-mass condition next to the quotation names the 1 m wall and does not repeat "If one can violate the quantum inequality restrictions", which is the sentence the paper puts immediately before that estimate. The proviso is in the draft, under the wrong heading.
2. Verdict item 3 says the abstract "rounds" 5.2 × 10⁻⁴ to four orders. Sec. 3.4 uses the same "four orders" wording next to those two energies. The ratio 5.2 × 10⁻⁴ (3.3 orders) is correct either way.
3. The W4 reading says "1 µm sphere in a 4 µm cylinder." The paper's Fig. 10 caption says both figures are diameters.

---

## RESEARCH-12 · PASS WITH NITS

### Codex check-2 items

All resolved.

1. G1, G1b and G2 are labelled as single-reader at the time of the draft (Codex and Claude blocked). This pass reopened all three, and the quotations match. See below. The arithmetic is written out and marked conditional.
2. The 2 × 10⁻¹⁷ terrestrial figure is attributed only to Caputo. The Unnikrishnan abstract has no number.
3. MICROSCOPE is reported as η at the few × 10⁻¹⁵ level for the named pairs. The universal-cutoff wording is gone. The Eöt-Wash result is kept in m/s², with the abstract's own η.

Recomputed: 2 × 10⁻¹² / 10⁻²¹ = 2 × 10⁹ (9.30 orders); 7 × 10⁻¹² / 10⁻²¹ = 7 × 10⁹ (9.85 orders). The draft's "9.3–9.8" rounds the upper end. Podkletnov, using the draft's assumed inputs: 6 × 0.6 = 3.6 g/cm²; 0.0005/3.6 = 1.39 × 10⁻⁴; 0.003/3.6 = 8.33 × 10⁻⁴ cm²/g; 17.14–17.92 orders above 10⁻²¹. The draft's 1.4 × 10⁻⁴ to 8.3 × 10⁻⁴ and 17.1–17.9 match. At these f, −ln(1−f) differs from f only in the third digit. Eöt-Wash η uncertainty 1.8 × 10⁻¹³ against a MICROSCOPE scale of a few × 10⁻¹⁵ is about 1.8–1.9 orders. "About two orders weaker" is acceptable.

### Sources opened

- arXiv:2209.15487 PDF and abs page. Title, PRL 129, 121102, and DOI match. The abstract η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵ at 1σ matches. The full text has "The reference instrument provided a null result, η(Pt, Pt) = [0.0 ± 1.1 (stat) ± 2.3 (syst)] × 10⁻¹⁵, showing no sign of unaccounted systematic errors in Eq. (5)." "Temperature variations are the main source of systematic errors" is in the full text (the PDF hyphenates "sys-tematic", which is why a naive string search misses it). **APS journal page NOT OPENED.**
- arXiv:0712.0607 abs page and PDF. Both abstract sentences match, including Δa = (0.6 ± 3.1) × 10⁻¹⁵ m/s², the 1 m to infinity range, the order-of-magnitude improvement, and the 8.8 × 10⁻¹⁵ m/s² space-fixed bound at 95% confidence. The abs-page abstract gives η = (0.3 ± 1.8) × 10⁻¹³. The PDF writes the same number as η_Earth,Be−Ti. Be and Ti are in the paper. **APS journal page NOT OPENED.**
- Caputo 2006, IAS PDF (HTTP 200, three pages), J. Astrophys. Astr. 27, 439–441. This was the blocked full text. It matches: λ = 7 × 10⁻¹² (mercury cylinder) and λ = 2 × 10⁻¹² (lead cube); units stated in "λ < 10⁻¹⁴ g⁻¹ cm²"; "A better result is that of Unnikrishnan et al. (2002) with λ < 2 × 10⁻¹⁷" and "11,000 minutes" of Wang et al. (2000) gravimeter data during the 1997 eclipse in China; "Eckhard" in the body, with the best upper limit "λ < 2 × 10⁻²¹" from Williams et al. (1976); the reference list dates Unnikrishnan et al. 2002 and spells Eckhardt.
- Eckhardt 1990, APS abstract page (HTTP 200 this pass). "h ≤ 1.0 × 10⁻²¹ g⁻¹ cm²" and "6 orders of magnitude smaller than geophysical constraints." Phys. Rev. D 42, 2144, published 15 September 1990. **Full text NOT OPENED.** The factor-of-two difference from Caputo's "λ < 2 × 10⁻²¹" is real and is already flagged.
- Unnikrishnan, Mohapatra and Gillies, APS abstract page (HTTP 200) and INSPIRE. Published 12 February 2001, Phys. Rev. D 63, 062002. Both abstract sentences match, including "the lowest bound ever from a terrestrial experiment." No numerical bound is in the abstract. **IIAP PDF NOT OPENED** (not retried after the earlier TLS failure). **Full text NOT OPENED.**

The G1/G1b/G2 quotations and numbers are no longer single-reader. The draft's warning was accurate for Codex check 2 and Claude check 3. It can be retired now that this pass opened the three sources.

### Nits

1. "9.3–9.8 orders" rounds 9.85 down. "9.3–9.85" is the exact log range.
2. The status paragraph still says every G1/G1b/G2 quote rests on one reader. That was true of the two earlier engines. It is not true after this pass.
3. "the best opened measurements" is a ranking the sources do not establish.

---

## RESEARCH-03 slice 2 (AG13) · PASS WITH NITS

### Codex check-2 items

All resolved.

1. The photon benchmark is separated from the authors' three-order comparison. 11 W/c = 36.7 nN (c = 2.9979 × 10⁸ m/s gives 36.69 nN). 10 µN / 36 nN = 278, and log₁₀(278) = 2.44. The draft says the authors compare 10 µN with their own data, not with 36 nN.
2. The register says "not reproduced at the published claimed magnitude in this setup", keeps both the journal's "at least two orders" and the conference's "more than three", and keeps the Q and power caveats.
3. The NTRS file is described as the one-page downloadable abstract. The full AIAA paper is cited from S1's reference [22] as AIAA 2014-4029 and is marked not opened.
4. The thermal-stress artifact is limited to S1's own setup.
5. The CEAS citation is volume 14, pages 31–44, 2022 issue, online 27 July 2021. Crossref agrees: published-print January 2022, published-online 27 July 2021, issue 1, pages 31–44.

### Sources opened

- CEAS Space Journal article, Springer open-access HTML (HTTP 200 this pass). The body quotations do not rest on one reader after this pass. The abstract matches, including "no thrust values", "below the force equivalent from classical radiation", and "at least two orders of magnitude." The body matches: ≥10 µN and "three orders of magnitude above our data"; 11 W and 36 nN; "around 10 W compared to 40–80 W"; amplifier "more than 60 W" (2.5 A at 24.6 V); TM212 at 1943 MHz with Q 430 versus White's 7123; 1914 MHz, S11 −45 dB, Q 477, TE312; Fig. 9 caption "Loaded Q A = 741, Q B = 477, Q C = 430, Q D = 330"; Fig. 10 caption "Simulation of eigenfrequency modes corresponding to frequency peaks in Fig. 9"; the thermal-expansion paragraph; the screw-mounted 20 µN versus about 1 µN/W, attributed to mechanical stress; "pass consistency checks like being dependent on the orientation"; "large stainless-steel vacuum chamber" in §4.1; battery "black box" in §4. Yang et al. "0.7 mN at a power of 230 W" is an attribution in this paper, with ref. [20] = J. Propuls. Technol. 37(2), 362–371 (2016). Ref. [3] is J. Propuls. Power 33(4), 830–841 (2017). Ref. [22] is AIAA 2014-4029. The Shawyer Eq. (1) conclusion sentence matches. **Yang 2016 primary NOT OPENED. AIAA 2014-4029 NOT OPENED.**
- Conference PDF on tu-dresden.de (HTTP 200). "rules out previous test results by more than three orders of magnitude" is present (two-column extraction interleaves it with another sentence, but the words are contiguous). "1,914 MHz", "−45 dB", and "unloaded Qu factor of approximately 23,000" are present. "477" and "TE312" are not in this PDF. The only "477" hit is the citation "103477".
- NTRS 20140006052 PDF: one page, 12,200 bytes, created 23 Jan 2014. "ambient atmospheric pressure", "Thrust was observed on both test articles", the null article, "Cannae LLC of Doylestown, Pennsylvania", and the quantum-vacuum sentence all match. The live NTRS citation page lists the Joint Propulsion Conference, Cleveland, OH, 28–30 July 2014, publication date 28 July 2014. **The 2 Nov 2026 archive NOT OPENED.** The live abstract already contains the sentences the draft quotes, so the archive is not needed for those sentences.
- NASA PDF 20170000277 (White et al. author copy): loaded Q_L = 7123 and "1.2 ± 0.1 mN/kW" are in that file. **The Journal of Propulsion and Power typeset page NOT OPENED.** S1's attribution of 7123 is consistent with this NASA copy.

The loaded/unloaded estimate is labelled [I]. S11 = −45 dB gives |Γ| ≈ 0.0056. For a lossless resonance |(β−1)/(β+1)| ≈ 0.0056 implies β ≈ 0.99, so Q_u = Q_L(1+β) ≈ 950. The draft's "roughly 2 × 477 ≈ 950" is the right approximation. It does not explain the conference figure of about 23,000. The draft does not claim that it does.

### Nits

1. "Tuned resonance (figures also in the conference version, per Codex)" can be read as covering the Q = 477 and TE312 sentence. Those two are in the journal only. The conference PDF has 1,914 MHz, −45 dB, and unloaded Q_u ≈ 23,000.
2. "measured or simulated is not stated here" is true of the journal. The conference PDF states the 23,000 together with the measured reflection at 1,914 MHz. The draft already says the journal does not explain the gap.

---

## RESEARCH-14 · PASS WITH NITS

### Codex check-2 items

All resolved.

1. The 3σ limits are split by condition: 100 µg at 6.5 kA (2.2 kV, 484 J, ~150 µs) and 48 µg at 4.3 kA (1.3 kV, 1402.7 J, ~2 ms). The abstract's ±48 µg is not applied to the 6.5 kA discharges. The paper's "lower limit" is described as a sensitivity, an upper bound on a detectable acceleration change under those conditions.
2. 41.11 mg / 48 µg = 856, and 41.11 mg / 100 µg = 411. The draft says the comparison is across different discharge conditions.
3. The gas-expansion and EMP sentences are quoted as the authors' own attributions, with the printed misspellings.
4. Venues match Crossref: D2 is the 51st JPC, Orlando, 2015, DOI suffix 4080; D3 is the 52nd JPC, Salt Lake City, 2016, DOI suffix 4919; D4 is the same meeting, DOI suffix 4988.
5. Hathaway remains metadata only. This pass also could not open the article or the abstract. Crossref confirms Hathaway, Cleveland and Bao, Physica C 385(4), 488–500, April 2003. The draft does not use the unverified 0.001% or ≤550 rpm snippets. It uses D2's second-hand account instead.

Recomputed ratios: 41.11 mg = 41,110 µg; 41110/48 = 856.5; 41110/100 = 411.1. The draft's 856 and 411 are the truncated forms of those ratios.

### Sources opened

- D1 PDF. SP2020_00278, Space Propulsion 2020+1, 17–19 March 2021, authors Monette, Kößling, Neunzig, Tajmar. Abstract: "Our tests reveal the presence of mechanical artefacts but no thrust." The <5 nN / laser / voice-coil sentence matches. The 0°/90° sentence and the "mechanical connections susceptible to vibration" sentence are in the conclusion and match.
- D2 PDF, created 11 July 2015. The 150 m sentence and the solenoid "no anomaly" / direct-discharge "inconclusive" / "assembly broke" sentences match. The Hathaway paragraph on p. 1 matches: "could show no evidence of a weight changing effect", "400 rpm, an order of magnitude less", and "50 times better … inconclusive as to the existence of the claimed effect."
- D3 PDF, created 6 July 2016. "278 g", "140 mg", "21 days" match the introduction. The abstract's "polarization-induced" is hyphenated across a line, as the draft says. The conclusion's "similar trends and magnitude" sentence matches. "several milli-grams per day" and "composed of waxes which is different than the claimed results from Kita" match the conclusion. The mixture "carnauba wax, rosin and beeswax" is in the abstract. Kita's 1,2,3-trichlorobenzene is in the introduction.
- D4 PDF, created 6 July 2016. Abstract ±48 µg and "lower limit" match. Conclusion p. 13 (PDF p. 13) has the 100 µg / 6.5 kA / 2.2 kV / 484 J / ~150 µs and 48 µg / 4.3 kA / 1.3 kV / 1402.7 J / ~2 ms pairing, and the "up to 6.5 kA" sentence. "significant acoustic signal" is on p. 4. "machanical", "aquisition" and "belive" are printed as quoted. Table 1 columns are 232, 373, 530, 685, 859 J and 41.11, 54.25, 71.38, 56.53, 83.51 mg. The p. 13 heading is "Recoil/Acousic Signal Analysis"; the draft's "[sic]" is not in the PDF. The body quotations match.
- D5: Crossref only. **ScienceDirect article NOT OPENED.**

### Nits

1. "We successfully replicated the mechanical impulse, but we could not generate repeatable gravity like signals" is in the D4 abstract and refers to the "previous" small-scale experiments, not to the present series by itself. The present paper's gas-expansion account is quoted separately and is accurate.
2. D3's conclusion also says Kita "reported weight anomalies of up to 140 g". The introduction, which the draft quotes, says 140 mg. The draft's quotation is the introduction. The paper's own conclusion disagrees with its introduction by three orders, and the register does not mention that.
3. "the authors attribute the drifts" is a step stronger than the conclusion's "Our results suggest that such weight anomalies can be easily explained by a combination of balance drift and non-ideal seals." The paper does say the seals "allow for gas leaks that can lead to large drifts."
4. The heading "[see status line below]" under D4 does not point at a status line.
5. Crossref spells Lőrincz as Lörincz (ö). The PDF uses ő. The draft's own author line follows the PDF.

---

## RESEARCH-15 · PASS WITH NITS

### Codex check-2 items

All resolved.

1. The Measurement issue is "172 (February 2021), 108917", with the author-PDF header's 2020 kept visible. Crossref published-print is 2021-02, volume 172, article 108917. The PDF header really does say "(2020)".
2. γ is defined from Eq. (2). The rendered p. 1 shows γ = Δm / (m₀ ΔT) = 3k_B / (m₀ c²), which is fractional mass change per temperature change, in K⁻¹. The bound is γ_all < 1.8 × 10⁻⁸ at 3σ, for Cu, Pt and Al₂O₃, with the conclusion's 1,065 °C. The register does not say the whole class of temperature dependence is ruled out.
3. W2 states 0.1 mg resolution, the ±0.3 mg 3σ threshold, 10 kV, and limits the "close to three" and "two orders" sentences to Porcelli, Filho and Minotti and to the tested configurations. The Ivanov and Bhatt–Becker caveats are in the draft.
4. W1 is a partial replication, with the non-spinning detector stated, and the venue is the 51st JPC, Orlando, 2015, DOI suffix 4081. Crossref's online date is 23 July 2015; the PDF creation date is 22 July 2015, as the draft says. Crossref author order is Tajmar, Lörincz, Boy. The PDF order is Boy, Lőrincz, Tajmar.

Recomputed: 10⁻⁶ / 1.8 × 10⁻⁸ = 55.56; log₁₀ = 1.74. "More than two orders" needs a comparator above 1.8 × 10⁻⁶ K⁻¹. Table 1 (text layer) lists Dmitriev at 1–10 × 10⁻⁶ and Liangzao at ≈ 1 × 10⁻⁶, and this work at < 1.8 × 10⁻⁸ over 33 °C–1060 °C. The draft's statement that the authors' "more than two orders" holds only for Dmitriev's upper values is correct. Table 2 has the Pt run at T_max 1065 °C, matching the conclusion.

### Sources opened

- W1 PDF. All five quotations match, including "that effects other rotating masses" (the paper's verb), "The assembly weights around 150 kg", "28,000 RPM", "vibration artefact", the p. 11 airflow sentence, and "(however, our detector was not spinning)". Printed p. 8 has "both generator and detector flywheel spinning … was not possible to realize." The reference list includes US 3,626,605 (1971), 3,626,606 (1971) and 3,823,570 (1974). **The patent documents NOT OPENED.** The years are as the paper cites them.
- W2 PDF, header "Journal of Electrostatics 107 (2020) 103477". Abstract sentences match, including "down to +/-0.3mg" and "No force was detected for a variety of configurations". Printed p. 6, end of §3: "Taking a 3σ approach, we can say that up to 10 kV, all signals averaged along the on-period below 0.3 mg are noise. Our accuracy is therefore +/- 0.3 mg." The 0.1 mg resolution is in §3. The conclusion matches the Porcelli/Filho "close to three orders" and Minotti "two orders" sentence, and the Ivanov "one order of magnitude, however this is quite close to our resolution." §4.5 continues onto printed p. 8, immediately before the Conclusion, and says the null "may not completely rule out the claim due to the exact replica uncertainties." The 2.1 kV discharge is in that section. The conclusion's separate "ruled out by an order of magnitude, but … should be re-checked with a higher resolution" matches. DOI 10.1016/j.elstat.2020.103477 confirmed by Crossref. **Elsevier journal page NOT OPENED.**
- W3 PDF, rendered p. 1 and text extraction. The abstract's 10⁻⁶ claim, the 3σ limit < 1.8 × 10⁻⁸ for Cu, Pt and Al₂O₃ to above 1000 °C, and "more than two orders of magnitude" match the page image. The conclusion's Dmitriev [6–8] and Liangzao [9] sentence matches. Table 1 header is |γ| [1/K], not γ [1/K]. **Elsevier journal page NOT OPENED. Dmitriev and Liangzao papers NOT OPENED.**

### Nits

1. Line 6 still says check 3 could not reopen the three PDFs, so the quotes rest on the controller plus Codex. Later Claude rounds and this pass both opened the live PDFs. The sentence is stale. The garbled "(folder root; CHECK-1.txt`)" is still in that line.
2. Table 1's column is |γ| [1/K]. The draft writes "γ [1/K]". The numbers themselves match, and the comparison uses magnitudes.
3. When the draft reports the Crossref author list it spells Lőrincz with ő. Crossref spells Lörincz with ö.
4. The W2 register line "thrust without ionization was not detected … up to 10 kV" is the right summary for the non-discharge runs. The leakage run was a 2.1 kV discharge. The draft already says that in the W2 scope paragraph. The register line does not repeat it.

---

## What this pass did not open

- EPL and A&A publisher HTML (C1, C2). arXiv abstracts and DOI links were opened. ALPHA-g's reference list independently names both papers.
- APS full texts for MICROSCOPE, Eöt-Wash, Eckhardt and Unnikrishnan. arXiv copies or the APS abstracts were opened, as noted above.
- IIAP PDF, Yang 2016, AIAA 2014-4029, the Journal of Propulsion and Power typeset file, the Elsevier journal pages for W2 and W3, Hathaway 2003, the Wallace patents, and the Dmitriev and Liangzao papers.
- CERN press release and CDS 2931120.

No number from a page this pass could not open is treated as confirmed, except where the draft already confines it to a source that was opened (Caputo's report of Eckhardt and of Unnikrishnan; S1's report of Yang; D2's report of Hathaway; W3's report of Dmitriev and Liangzao).
