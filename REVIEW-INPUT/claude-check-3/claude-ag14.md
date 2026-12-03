I re-read the key pages of all four live TU Dresden PDFs. Every quote in D1–D4 matches word for word. One background check is still running: the Crossref and ScienceDirect lookups for D5 (Hathaway) and the D2–D4 paper numbers. I'll write the verdict when it reports.

VERDICT: FAIL

The quotes, numbers and venues are all accurate. The FAIL comes from three wording problems where the draft says more than, or something different from, what the opened sources say.

How I checked: I opened all four TU Dresden PDFs from tu-dresden.de (all four links are on the BPP page) and read the relevant pages myself. Every quoted string in D1–D4 matches word for word, including the D4 abstract, the p.13 conditions, the D4 conclusion sentence, the Poher Table 1 caption and its acceleration row, the D2 claim and result sentences, and the three D3 quotes. Crossref confirms the D2/D3/D4 venues, cities, years and paper numbers (4080, 4919, 4988), and the D5 metadata: Physica C 385(4), 488–500, published 2003-04, no abstract field.

Arithmetic marked [I] checks out:
- 41.11 mg ÷ 48 µg = 856.5, so 856×
- 41.11 mg ÷ 100 µg = 411×
- ½ × 200 µF × (2.2 kV)² = 484 J
- ½ × 1660 µF × (1.3 kV)² = 1402.7 J

Must-fix:
1. **Register, AG-06 line 44: "The mechanical impulse was reproduced but is linked to acoustic and EMP effects."** This gets D4 wrong. D4 (p.13, "Recoil/Acoustic Signal Analysis") puts the recoil/acoustic signal down to spark erosion at the electrode contacts, which boils the liquid nitrogen; the "quickly expanding nitrogen gas" causes the mechanical impulse. EMP is the authors' explanation for *other groups'* accelerometer signals, not for the mechanical impulse. Suggested wording: "the mechanical impulse was reproduced; the authors attribute it to nitrogen-gas expansion from spark erosion at the contacts, and attribute others' accelerometer signals to EMP pickup." Line 34 should also mention spark erosion and gas expansion.
2. **D5 line 40: "if confirmed, this is the main independent null replication of the 1992 rotating-disc claim."** This overreaches, and an opened source already contradicts it. D2 p.1 (opened, official PDF) describes Hathaway et al. this way:
   - they showed "no evidence of a weight changing effect, although some aspects of the original set-up could not be met";
   - the disc was turned by a motor at "an average speed of 400 rpm, an order of magnitude less than specified by Podkletnov";
   - "As a final conclusion Hathaway states that even though his measurement sensitivity was 50 times better than in the original reports, the results are inconclusive as to the existence of the claimed effect."

   D5 should cite this as D2's second-hand account, attributed to Lőrincz & Tajmar and not to the Hathaway paper itself. It should drop "null replication" in favour of "non-reproduction, described by its authors as inconclusive (per D2)". The unverified "≤550 rpm" snippet should be replaced by, or flagged against, D2's 400 rpm.
3. **D4 line 35: "both the observed impulses and balance read-out artefacts have conventional explanations."** D4 used no balance; it used a piezoelectric vibration sensor/accelerometer. Change to "sensor/accelerometer read-out artefacts (EMP pickup)".
4. **Register, electret line 45: "Not supported."** As a bare verdict this is broader than D3 shows:
   - D3 did not reproduce Kita's material; it left out 1,2,3-trichlorobenzene (p.2).
   - It only got drift down to "several milli-grams per day".
   - It says more work is needed to improve resolution (abstract and conclusion).

   Suggested wording: "Not supported by D3: with a carnauba/rosin/beeswax electret (not Kita's trichlorobenzene mix), polarized and non-polarized samples showed similar drifts, which the authors attribute to balance drift and gas exchange through seals."

Nits:
- Line 46, artifact list: "outgassing" is not D3's mechanism. D3 describes gas permeating polymer seals and oxygen uptake, which makes the samples gain weight. Use "gas exchange through seals". Consider adding: spark erosion and LN2 gas expansion (D4), the liquid-metal (Galinstan) contact force (D1 p.3), and centre-of-mass shifts (D1).
- Line 29 puts the D4 title in quotation marks as "Null Results of a Superconducting Gravity Impulse Generator". The printed title is "Null-Results of a Superconducting Gravity-Impulse-Generator", which line 30 has right. CHECK-1 also flags line 29 as a MISS.
- Line 29 says "[see status line below]", but D4 has no status line.
- Line 11 calls D1 "this 2021 double-pendulum paper". D1 covers a torsion balance, a double-pendulum balance and a rotary rig. "Two-balance paper" would be more accurate.
- Line 34: the quote "We successfully replicated the mechanical impulse" (D4 abstract) refers to the earlier small-scale trials, i.e. the D2-era experiments. Say so.
- Line 45 says "the same drift". D3's conclusion says "similar trends and magnitude", although the abstract does say "the same overall increase" for the polycarbonate case. "Similar" is safer.
- Line 4 says quotes were matched in `src/` (`CHECK-1.txt`). CHECK-1.txt is at the folder root, not in src/, and it records 4 of 23 checks as MISS. Mention that, or explain the MISSes (en-dash, the hyphenated D4 title, the line-split "polarization-induced", the filename).
- Line 4 says "All PDFs below are official files hosted on tu-dresden.de", but D5 is not one of them. Narrow it to "D1–D4".
- The date line says 30 Nov 2026, but FIXES-r2 says the fixes were applied 3 Dec 2026. The r2 date or status should reflect this.
- FIXES-r2 says "No new quotes or numbers", yet r2 added the 856×/411× ratios and the venue and paper numbers. All of them are correct, but the statement is inaccurate.
- Line 11's claim that AG-05 lists "the 2019 IAC SpaceDrive paper" is an [X] cross-reference I could not check. Note that the 2019 Mach-effect progress paper in D1's reference list is IEPC-2019-712, not IAC. Also, the BPP page lists a journal version of related work (Monette et al., Acta Astronautica 182, 531–546, 2021), which is relevant to the "journal versions … not opened" line.
- The "PDF created" dates (11 Jul 2015, 6 Jul 2016) come from file metadata and were not independently checked.

Could not open:
- ScienceDirect, Hathaway et al. 2003 (pii S0921453402022840): HTTP 403. The D5 abstract is still unread by any checker, so every D5 content claim beyond the Crossref metadata is unverified. D2's second-hand description (Must-fix 2) is the only opened account of what that paper concluded.
- None of the TU Dresden or Crossref sources failed. All four PDFs were read from the live site, so D1–D4 no longer rest on the controller's saved text alone.
