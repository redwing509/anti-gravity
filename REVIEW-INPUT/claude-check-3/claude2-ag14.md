VERDICT: FAIL

Must-fix:
1. Line 46 (Register, electret): the draft quotes the paper as saying its material "was composed of waxes which is different than the claimed result". The paper's conclusion (p. 10) reads "...which is different than the claimed **results** from Kita…". This sentence was added in round 3, and CHECK-1.txt never tested it. Fix the quote to "claimed results".
2. Line 34 (D4): the section heading is put in quotes as "Recoil/Acoustic Signal Analysis", but the PDF prints "Recoil/Acous**i**c Signal Analysis". Either quote it as printed with [sic], as the draft already does for "machanical", or drop the quotation marks.
3. Line 34 (D4): "Both attributions are the authors' own:" is followed by "we observed and measured a significant acoustic signal during impulses through the superconductors." That sentence (p. 4, objectives section) only reports an observation. It attributes nothing, so it does not support the claim it is attached to. Replace it with the paper's actual attribution sentences (p. 13): "Our explanation for the cause of the signals previously reported by others is the influence of the emitted electromagnetic pulse on their sensors and data aquisition systems." and "Leading us to belive that the reported recoil effect is caused by the gas expansion originating from the contact region of the superconductor." Both are [sic] as printed.

Earlier must-fixes from round 1 of this check:
- (1) Mechanical impulse attribution (spark erosion → LN2 vaporisation → gas expansion; EMP blamed for other groups' signals): RESOLVED. It matches D4 pp. 9 and 13.
- (2) D5 overclaim removed; D2's second-hand Hathaway account added: RESOLVED. The quotes "could show no evidence of a weight changing effect, although some aspects of the original set-up could not be met", "an average speed of 400 rpm, an order of magnitude less than specified by Podkletnov" and the "50 times better … inconclusive" sentence all match D2 p. 1 word for word.
- (3) "sensor/accelerometer" replaces "balance": RESOLVED. D4 used a piezoelectric vibration sensor (p. 13).
- (4) Electret verdict narrowed to "not supported by D3": RESOLVED in substance. The material difference, the "several milli-grams per day" drift and the call for gas-tight containers all match. The new quote does carry the "result/results" error in must-fix 1.

Verified as accurate:
- **D1:** venue, dates, paper ID, abstract, the 5 nN line, the 0°/90° line and the vibration line.
- **D2:** Podkletnov claim, solenoid/inconclusive result.
- **D3:** the 278 g / 140 mg / 21 days line, the "polarizationinduced" line and its join note, the conclusion quote.
- **D4:** abstract (±48 µg, "lower limit"), conclusion (6.5 kA), the per-condition limits (100 µg / 6.5 kA / 2.2 kV / 484 J / ~150 µs; 48 µg / 4.3 kA / 1.3 kV / 1402.7 J / ~2 ms), the p. 13 "machanical" quote, Table 1 caption and acceleration row, the 232–859 J range.
- **Arithmetic [I]:** 41.11 mg ÷ 48 µg = 856.5, which rounds to 856; 41.11 mg ÷ 100 µg = 411.1, which rounds to 411. Both correct.
- **Venues and paper numbers:** confirmed live. The TU Dresden page lists AIAA-2015-4080 (Orlando), AIAA-2016-4988 and AIAA-2016-4919 (Salt Lake City). Crossref gives DOIs 10.2514/6.2015-4080, 6.2016-4988 and 6.2016-4919 with the 51st and 52nd JPC. All four file names on the TU page match the draft.

Nits:
- Line 3 status still says "DRAFT r2 … Claude check 3 pending" although round 3 fixes are applied. Update it.
- Line 29: the D4 header says "[see status line below]", but there is no status line below it. Remove it or add the line.
- Line 4: "Quotes were matched in src/ (CHECK-1.txt)" overstates things. CHECK-1 has 4 MISS lines. It also predates the r2/r3 additions (D3 "waxes" sentence, "several milli-grams per day", the D4 conditions, the "machanical" quote, the D2 Hathaway quotes). Re-run it or narrow the sentence.
- Line 34: "We successfully replicated the mechanical impulse…" is from D4's abstract but describes the *earlier* small-scale trials (D2 era). Say so.
- Line 46: "carnauba/rosin/beeswax-type wax material". Rosin is a resin; the paper gives 45% carnauba, 45% rosin, 10% beeswax. Also "attribute the drifts to balance drift and gas exchange" is stronger than the paper's "Our results suggest that such weight anomalies can be easily explained by…". Prefer "suggest".
- Line 21: the D2 reading leaves out D2's 15 mg upper limit from the optical accelerometer. It also leaves out D2's finding that EMP caused mechanical vibration in the piezo sensor. "Partial null" is still a fair reading.
- Line 50 (Not opened): add the Hathaway 2003 abstract and full text (D5), Kita's patents, Poher's papers and universons.org (the source of Table 1), and Schroeder's site.
- Line 37: D5 carries no tag. Consider marking it [NF] for the abstract.

Could not open:
- **ScienceDirect** for Hathaway et al. 2003 (HTTP 403). The abstract is still unread by any checker, as the draft already says.
- **Crossref** for 10.1016/S0921-4534(02)02284-0 (HTTP 429). D2's reference list does confirm the authors, title, Physica C vol. 385, 2003 and pp. 488–500. The issue number "(4)", the DOI and the "2003-04" date rest on the controller's single reading of Crossref.
- **The D1–D4 PDFs** were not re-downloaded. I checked quotes against the saved text in src/ (null-impulse.txt, the JPC-*.txt files, SPC-*.txt). The TU page confirms all four PDFs are hosted there under those file names. The "PDF created" dates for D2–D4 rest on the controller alone.
- **The [X] claim about AG-05's source list** (line 11): AG-05 was not opened, so this was not checked.
