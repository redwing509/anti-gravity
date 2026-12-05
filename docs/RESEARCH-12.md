# RESEARCH-12: Precision bounds that any "weight change" or "gravity shielding" claim must face

Status: Literature register. Controller check 1 done; Codex check 2 returned NEEDS-FIX and those fixes were applied; Claude check 3 returned PASS WITH NITS after further fixes; a Cursor cloud-agent re-check, substituting for the outstanding Codex re-check of the round-3 wording, returned PASS WITH NITS with no must-fix items (review/ag10-15-r3 commit 7e01e26, REVIEW-INPUT/cloud-recheck-r3.md on that audit-trail branch). Triple-check rule t1520u. Research documents only; no engine was installed or run. Please do not merge until James says yes.

Date: 30 Nov 2026, evening PST, Grok Bot controller. Quotes were matched against saved text in `src/` (`CHECK-1.txt`). Three sources (G1, G1b, G2) were opened only through the WebFetch tool because box curl was blocked (APS bot-check, IIAP PDF HTTP 500, IAS stub). Their verbatim excerpts are saved as `src/*-webfetch.txt` and marked [W].

Tags: **[P-arX]** = peer-reviewed, read as the arXiv preprint; **[P]** = peer-reviewed journal full text opened; **[W]** = opened via WebFetch only; **[R]** = repository abstract record; **[X]** = cross-reference to an earlier AG unit, not re-opened here; **[NF]** = not opened; **[I]** = the controller's own reasoning or arithmetic.

## Why this unit
Several earlier units (Podkletnov AG-06, Hayasaka AG-08, Allais AG-09 in progress, Biefeld-Brown AG-02) involve claims that an object's weight changes, or that something shields or alters gravity. This unit collects the best opened measurements of (a) whether gravity depends on what a body is made of, and (b) gravitational shielding. Any claim has to fit inside these limits or explain why they don't apply [I].

## (a) Composition dependence (weak equivalence principle)

### E1. Touboul et al. (MICROSCOPE), "MICROSCOPE mission: final results of the test of the Equivalence Principle", Phys. Rev. Lett. 129, 121102 (2022) [P-arX]
- arXiv:2209.15487 ; DOI 10.1103/PhysRevLett.129.121102.
- Abstract quote: "We found no violation of the WEP, with the Eötvös parameter of the Titanium and Platinum pair constrained to $\eta({\rm Ti, Pt})~=~ [-1.5 \pm 2.3~{\rm (stat)} \pm 1.5~{\rm (syst)}]~\times 10^{-15}$ at $1\sigma$ in statistical errors."
- Control pair (full text): "The reference instrument provided a null result, η(Pt, Pt) = [0.0 ± 1.1 (stat) ± 2.3 (syst)] × 10−15 , showing no sign of unaccounted systematic errors in Eq. (5)."
- Main systematic-error source, as the authors state it (full text): "Temperature variations are the main source of systematic errors."

### E2. Schlamminger, Choi, Wagner, Gundlach & Adelberger (Eöt-Wash), Phys. Rev. Lett. 100, 041101 (2008) [P-arX]
- arXiv:0712.0607 ; DOI 10.1103/PhysRevLett.100.041101. Ground-based rotating torsion balance, Be vs Ti.
- "Our result Delta a=(0.6+/-3.1)x10^-15 m/s^2 improves limits on equivalence-principle violations with ranges from 1 m to infinity by an order of magnitude."
- "Space-fixed differential accelerations in any direction are limited to less than 8.8x10^-15 m/s^2 with 95% confidence."

## (b) Gravitational shielding (Majorana-type absorption)

**Verification status of G1, G1b, G2 (r2):** Codex check 2 could NOT open the publisher pages (IAS 403, APS 403, IIAP 500; Claude check 3 also got 403 on IAS and APS), so the quotations in this section were NOT independently reproduced by check 2. On 3 Dec 2026 the controller re-opened all three through WebFetch (IAS full text of Caputo; APS abstract pages for Eckhardt and Unnikrishnan et al.) and the quoted wording matched (the only discrepancy is the Caputo-versus-Eckhardt value, G1b). Excerpts are saved in `src/webfetch-reopen-20261203.txt`. Claude check 3 could not open them either, so at that time the quotations were single-reader. The cloud-agent re-check opened the IAS Caputo full text and the APS abstracts for Eckhardt and Unnikrishnan et al., and the quotations matched, so they are no longer single-reader.

### G1. Caputo 2006, "On New Limits of the Coefficient of Gravitation Shielding", J. Astrophys. Astr. 27, 439–441 (review note) [W]
- https://www.ias.ac.in/article/fulltext/joaa/027/04/0439-0441
- The historic positive claim: "One experiment made with the mercury cylinder as shield led to conclude that λ = 7 10− 12, while the experiments made with the lead cube concluded that λ = 2 10− 12."
- Best bound in the review: "the most stringent limit on gravitation absorption, is that of Eckhard [sic] (1990) who, in a brief note, using the Laser ranging to the Moon data of Williams et al. (1976), gave what is now the best upper limit λ < 2 10− 21." Units: Caputo's page gives units only in the sentence "λ < 10⁻¹⁴ g⁻¹ cm²"; the units for the quoted values are taken from that sentence and from Eckhardt's abstract (g⁻¹ cm²) [I].
- Terrestrial bound as Caputo reports it: "A better result is that of Unnikrishnan et al. (2002) with λ < 2 10− 17". Caputo's text says this used 11,000 minutes of gravimeter data from Wang et al. (2000) taken during the 1997 eclipse in China. The Unnikrishnan et al. abstract itself gives no number ("the lowest bound ever from a terrestrial experiment"), so the 2 × 10⁻¹⁷ value is known only through Caputo.
- Citation-year flag [I]: Caputo's reference list dates Unnikrishnan et al. to 2002 (PRD 63, 062002). The APS abstract page (G2) shows "Phys. Rev. D 63, 062002 – Published 12 February, 2001". Use 2001.
### G1b. Eckhardt 1990, "Gravitational shielding", Phys. Rev. D 42, 2144 (primary for the lunar-laser-ranging bound) [W]
- APS abstract page (opened via WebFetch; box curl got the APS bot-check): "Results of the lunar laser ranging experiment show that the Majorana gravitational shielding constant is h≤1.0×10−21 g−1 cm2. This is 6 orders of magnitude smaller than geophysical constraints."
- **Discrepancy [I]:** Caputo's review (G1) gives Eckhardt's limit as "λ < 2 10− 21". The primary abstract says h ≤ 1.0 × 10⁻²¹. This register uses the primary value. The two differ by only a factor of 2, which does not change any conclusion.

### G2. Unnikrishnan, Mohapatra & Gillies, "Anomalous gravity data during the 1997 total solar eclipse do not support the hypothesis of gravitational shielding", Phys. Rev. D 63, 062002 (2001) [R][W]
- APS abstract page https://journals.aps.org/prd/abstract/10.1103/PhysRevD.63.062002 and IIAP repository record http://prints.iiap.res.in/handle/2248/3145 (both opened via WebFetch, abstract only; IIAP PDF link HTTP 500 to box curl). The 2 × 10⁻¹⁷ value (Caputo writes it as λ, not h; units g⁻¹ cm² assumed from the context) is cited through Caputo only; the Unnikrishnan full text was NOT opened and its abstract gives no number. The abstract does say they used the data "obtained before and after the eclipse to constrain the characteristic shielding parameter to the lowest bound ever from a terrestrial experiment."
- "We present arguments that rule out the recent suggestion by Wang et al. that their observations of anomalous gravity data during the 1997 total solar eclipse in China could be evidence for shielding of gravity of the Sun by the Moon, or could be pointing to some new property of gravitation."
- Relevant to AG-09 (Allais / eclipse anomalies) too [I].

## What these bounds mean for earlier claims [I], controller arithmetic, to be re-checked
- **Majorana vs. today:** Majorana's λ ≈ 2–7 × 10⁻¹² cm²/g (as reported by Caputo, G1) divided by 1.0 × 10⁻²¹ cm²/g (G1b) is 2–7 × 10⁹, i.e. 9.3–9.8 orders of magnitude. Conditional on those inputs and on the Majorana-absorption model (Eckhardt's own text was not opened). If Caputo's 2 × 10⁻²¹ is used instead the ratio is half as large.
- **Podkletnov [X]:** AG-06 recorded a claimant figure of "0.05–0.3%" weight loss above a 6 mm YBCO disk. That figure came from a Russian third-party rendering, Hermes-verified only, and was not re-opened here. Read as plain Majorana absorption, it would need λ ≈ f/(ρ·t). With an *assumed* ρ ≈ 6 g/cm³ (not sourced here) and t = 0.6 cm, that gives λ ~ 10⁻⁴ to 10⁻³ cm²/g, about 17 orders above the G1b bound (arithmetic: f = 0.0005–0.003, areal density 6 × 0.6 = 3.6 g/cm², f/(ρt) = 1.4 × 10⁻⁴ to 8.3 × 10⁻⁴ cm²/g; 17.1–17.9 orders above 1.0 × 10⁻²¹; the exponential-attenuation form gives nearly identical values). This is conditional on ordinary absorption and the assumed inputs. The underlying claimant document for 0.05–0.3% and 6 mm was NOT opened in this unit. **Caveat:** Podkletnov claimed a special superconducting mechanism, not ordinary mass absorption. So the Majorana bound limits only the "ordinary absorption" reading. The direct tests (e.g., Unnikrishnan 1996, Physica C, in AG-06) remain the relevant evidence.
- **Hayasaka gyroscope [X]:** AG-08's 1990 replications are null. The equivalence-principle limits (E1, E2) concern composition, not spin. They do not directly test a spin-dependent weight change, so this unit adds no new constraint there.
- **Biefeld-Brown [X]:** the forces are electrostatic or ion wind (AG-02). EP bounds are not the relevant test.
- Net: MICROSCOPE (E1) reports the Eötvös parameter η at the few × 10⁻¹⁵ level for Ti/Pt and Pt/Pt (dimensionless). Eöt-Wash (E2) reports an acceleration difference of (0.6 ± 3.1) × 10⁻¹⁵ m/s² for Be/Ti (< 8.8 × 10⁻¹⁵ m/s² at 95%), which corresponds to η = (0.3 ± 1.8) × 10⁻¹³ in the arXiv abstract. The two are in different units and the Be/Ti η limit is about two orders weaker than MICROSCOPE's. Both are null results for the named pairs under their stated confidence levels and force models; they do not rule out every conceivable composition dependence. The only positive shielding results in the opened sources are the historic Majorana values reported by Caputo (G1), which the later bounds exceed by ~9–10 orders (G1b). A claimed %-level weight change would have to be reconciled with the shielding bounds above (if it is ordinary absorption) or with a different mechanism for which these bounds do not apply [I].

## Not opened [NF]
- Eckhardt 1990 full text (abstract only, via WebFetch). Majorana 1919/1920 and Wang et al. 2000 (values known only through Caputo). Unnikrishnan 1996 Physica C and the Podkletnov claimant document (cross-referenced from AG-06, not opened here).  Unnikrishnan & Gillies 2000 PRD 61, 101101 (Zürich G bound; not opened). Lunar laser ranging EP papers (Williams et al.): not opened.
