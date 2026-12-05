# RESEARCH-10: Does antimatter fall up? Matter–antimatter "antigravity" claims vs. direct tests

Status: Literature register. Controller check 1 done; Codex check 2 returned NEEDS-FIX and those fixes were applied; Claude check 3 returned PASS WITH NITS after further fixes; a Cursor cloud-agent re-check, substituting for the outstanding Codex re-check of the round-3 wording, returned PASS WITH NITS with no must-fix items (review/ag10-15-r3 commit 7e01e26, REVIEW-INPUT/cloud-recheck-r3.md on that audit-trail branch). Triple-check rule t1520u. Research documents only; no engine was installed or run. Please do not merge until James says yes.

Date: 30 Nov 2026, about 8:30–9:00 PM PST; r2 fixes applied 3 Dec 2026. Written directly by the Grok Bot controller (no Hermes first pass). Every quote below was matched word for word against a saved text extraction of the source (`src/*.txt`, see `CHECK-1.txt`); publisher typography (superscripts, reference markers) is not preserved in the extractions and is normalised below.

Evidence tags: **[P]** = peer-reviewed primary source, opened; **[A]** = arXiv abstract page, opened (journal version not opened); **[O]** = official collaboration material (slides), opened; **[NF]** = looked for but not opened (NOT FOUND here); **[I]** = the controller's own reading, not a quote.

## Why this unit
In this project's list it is the unit whose claim concerns the *sign* of gravitational coupling (does antimatter fall up or down) and that has a direct published laboratory measurement of that sign [I]. The idea is that antimatter could be gravitationally repelled by ordinary matter. Earlier units (RESEARCH-01 to -09) cover propulsion-type claims (EHD, EmDrive, Mach effect, Podkletnov, Tajmar, Hayasaka, Allais) and frame dragging. None covered antimatter. Searched for "antihydrogen", "ALPHA-g", "Villata", "Dirac-Milne" in the earlier AG files on this box: 0 hits [I]. This is an internal-file search only; the claim that no earlier unit covered antimatter is limited to this project.

## Claims (pro-antigravity side)

### C1. Villata 2011, EPL 94, 20001 [A]
- arXiv:1103.4937, https://arxiv.org/abs/1103.4937 ; journal DOI 10.1209/0295-5075/94/20001 (journal page not opened).
- Quote: "we find that the gravitational interaction between matter and antimatter is a mutual repulsion, i.e. antigravity appears as a prediction of general relativity when CPT is applied."
- Quote: "This result supports cosmological models attempting to explain the Universe accelerated expansion in terms of a matter-antimatter repulsive interaction."
- Kind of evidence: theory only, no measurement [I].

### C2. Benoit-Lévy & Chardin 2012, "Introducing the Dirac-Milne universe", A&A 537, A78 [A]
- arXiv:1110.3054, https://arxiv.org/abs/1110.3054 ; DOI 10.1051/0004-6361/201016103 (journal page not opened).
- Quote: "a matter-antimatter symmetric cosmology, in which antimatter is supposed to present a negative active gravitational mass."
- Kind of evidence: a cosmology model: per the arXiv abstract the authors compare it with Type Ia supernova distance measurements, calculate primordial light-element abundances, and find the CMB acoustic scale at the degree scale. It is not a lab test [I].

## Direct tests

### T1. ALPHA Collaboration & Charman 2013, Nat. Commun. 4, 1785 [P]
- https://www.nature.com/articles/ncomms2787 , DOI 10.1038/ncomms2787 (open access, CC BY-NC-ND 3.0; opened in full).
- First direct free-fall-style test (per the paper's own abstract: "there have been no direct, free-fall style, experimental tests of gravity on antimatter"). Quote: "In the absence of systematic errors, we can reject ratios of the gravitational to inertial mass of antihydrogen >75 at a statistical significance level of 5%; worst-case systematic errors increase the minimum rejection ratio to 110."
- About antigravity: "We find that F <−12 is excluded by statistics alone, with a worst-case limit from systematic errors of F <−65. However, because the systematic effects are not very well characterized for such small | F |, it is more conservative to only exclude F <−65."
- Reading [I]: the same section also excludes F > 110 at the upper end (abstract: ratios >75 statistically, 110 worst case); F = −1 (exact antigravity) lies inside the range this test left open (it excluded only F < −65 conservatively), so in 2013 it was too coarse to settle the sign.

### T2. Anderson et al. (ALPHA-g) 2023, "Observation of the effect of gravity on the motion of antimatter", Nature 621, 716–722 [P]
- https://www.nature.com/articles/s41586-023-06527-1 , DOI 10.1038/s41586-023-06527-1 (CC BY 4.0, opened in full). Received 06 May 2023, published 27 September 2023.
- Main result: "we find that the local gravitational acceleration of antihydrogen is directed towards the Earth and has magnitude a_ḡ = (0.75 ± 0.13 (statistical + systematic) ± 0.16 (simulation)) g, where g = 9.81 m s⁻². Within the stated errors, this value is consistent with a downward gravitational acceleration of 1 g for antihydrogen."
- On antigravity: "The probability that our data are consistent with the repulsive gravity simulation is so small as to be quantitatively meaningless (less than 10⁻¹⁵). Consequently, we can rule out the existence of repulsive gravity of magnitude 1 g between the Earth and antimatter."
- On no gravity at all: "we estimate a probability of 2.9 × 10⁻⁴ that a result, at least as extreme as that observed here, could occur under the assumption that gravity does not act on antihydrogen."
- On cosmology: "Our results do not support cosmological models relying on repulsive matter–antimatter gravitation."
- Theory context from the paper's Abstract (reference markers omitted; the source has [6] after "attracted" and [7–10] after "matter"): "The theoretical consensus is that any laboratory mass must be attracted by the Earth, although some authors have considered the cosmological consequences if antimatter should be repelled by matter". Refs 7–10 in the paper include the Villata and Benoit-Lévy & Chardin papers cited above as C1 and C2.
- Reading [I]: if the two reported errors are treated as independent standard uncertainties and added in quadrature (√(0.13²+0.16²) = 0.206 g), 0.75 g sits 0.25 g below 1 g, i.e. about 1.2 combined-error units. That is consistent with normal gravity, as the paper itself says ("consistent with a downward gravitational acceleration of 1 g"). The quadrature sum is the controller's arithmetic, not the paper's, and is only an approximation.

### T3. ALPHA status at CERN SPSC 2026 (J.S. Hangst, slides) [O]
- https://indico.cern.ch/event/1637068/contributions/6887651/attachments/3220783/5739784/ALPHA_spsc2026.pdf (opened, text extracted).
- Quotes: "Huge milestone for 2025: Laser Cooling in ALPHA-g"; "We can laser cool the trapped atoms to ~10mK in either machine"; slide headed "ALPHA from 2026 onward – from the LOI 2025" (so it repeats the 2025 Letter of Intent); talk "Status and plans of the ALPHA Experiment", J.S. Hangst, 160th SPSC meeting, 17 Feb 2026; future list: "gravity with antimatter – precision measurements", "laser cooling in ALPHA-g ✔", "Be system for ALPHA-g✔", "commissioning of the other neutral traps in ALPHA-g".
- Reading [I]: the slides list precision gravity measurements as future work and mark laser cooling in ALPHA-g as done. They support only a statement about that presentation. They do not by themselves establish that no newer published result exists. Whether a newer ALPHA-g gravity number has been published was NOT VERIFIED by a systematic search in this pass.

## Not opened here [NF]
- Publisher DOI pages for C1 (EPL) and C2 (A&A, HTTP 500 in check 2): not opened; arXiv abstracts only. The C2 abstract says negative *active* mass; ALPHA-g measures the passive response, so the implication for that model depends on how it links the two sectors (not assessed).
- CERN press release (home.cern) came back empty to curl. CERN CDS Letter of Intent record 2931120 returned HTTP 403. Nothing from those pages is used.
- AEgIS and GBAR (other CERN antimatter-gravity experiments): not searched this pass. Results UNKNOWN.
- Formal rebuttals of Villata (comments in the literature): not found in this pass's arXiv query. Do not cite any.
- Classic theory arguments (Morrison 1958, Schiff 1958, Nieto & Goldman 1991): not opened and not used (ref [6] of ALPHA-g is Nieto & Goldman, Phys. Rep. 205, 221 (1991), per check 3's reading of the reference list; not opened). ALPHA-g's "theoretical consensus" sentence cites its own reference [6]; which works that covers was not verified here.

## Verdict for the register (controller, conservative)
- The claim that antihydrogen is repelled by Earth with magnitude 1 g is **ruled out** by direct experiment (ALPHA-g: repulsive-gravity simulation probability < 10⁻¹⁵) [P: T2]. Whether specific cosmological models need that exact condition is the models' business and not checked here.
- One caveat [I]: Dirac–Milne is stated in terms of *active* gravitational mass. ALPHA-g tests how antihydrogen *responds* to Earth's gravity (passive mass / free fall). ALPHA-g's own conclusion says its results "do not support" repulsive cosmologies. A full exclusion of every active-mass variant is the controller's caution point, not a claim in the paper.
- Precision: the reported errors are ±0.13 g (statistical + systematic) and ±0.16 g (simulation), about 0.21 g combined if added in quadrature (21% of 1 g; 27% of the measured 0.75 g). The 2023 result does not resolve a deviation from 1 g smaller than about 1–2 times the combined error (roughly 0.2–0.4 g) [I]; whether newer published results exist was not verified. That is a weak-equivalence-principle question, not usable "anti-gravity".
- Modeling value for this project: low. There is no device geometry to simulate. Keep as a literature-register entry [I].
