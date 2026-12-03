# RESEARCH-11: Warp-drive metrics and the energy conditions (Roadmap Phase 2 item 3, second half)

Status: Literature register. Controller check 1 done; Codex check 2 returned NEEDS-FIX and those fixes were applied; Claude check 3 returned PASS WITH NITS after further fixes; a Cursor cloud-agent re-check, substituting for the outstanding Codex re-check of the round-3 wording, returned PASS WITH NITS with no must-fix items (review/ag10-15-r3 commit 7e01e26, REVIEW-INPUT/cloud-recheck-r3.md on that audit-trail branch). Triple-check rule t1520u. Research documents only; no engine was installed or run. Please do not merge until James says yes.

Date: 30 Nov 2026, evening PST; r2/r3 fixes applied 3 Dec 2026. Written directly by the Grok Bot controller from arXiv abstract pages and arXiv full-text PDFs (author preprints, legitimate open copies). Quotes were matched word for word against saved text (`src/`, see `CHECK-1.txt`). arXiv text can differ from the journal version, so journal wording was not checked.

Evidence tags: **[P-arX]** = paper published in a peer-reviewed journal (journal identity given by its DOI link, which resolves to the journal record; the arXiv pages for W1, W2, W3 and R1 do not carry a journal-reference field), but the text read here is the arXiv preprint; the journal full text was not read, except W4. Where the arXiv abstract page and the latest arXiv PDF differ (R1), the later PDF wording is used;  **[arX]** = arXiv preprint only (no longer used after r2); **[P-W]** = peer-reviewed journal paper whose full text was read through WebFetch and later re-opened (W4; Springer open-access HTML confirmed in the cloud-agent re-check); **[NF]** = not opened; **[I]** = the controller's own reading.

## Why this unit
RESEARCH-04 covered frame dragging (the first half of Roadmap item 3). The roadmap also asks what GR allows for "published warp-like metrics" and energy conditions. AG-04 (job ag-research-04) was asked to cover warp-metric energy conditions too. Its extract step dropped its only warp source (Alcubierre, arXiv gr-qc/0009013) because Hermes's recorded quote was not verbatim. Its RESULT.md says: "Warp-metric energy-condition findings not extracted — no TRUE source covers them." This unit fills that gap with quotes checked word for word [I].

## Baseline

### B1. Alcubierre 1994, Class. Quantum Grav. 11, L73–L77 [P-arX]
- arXiv:gr-qc/0009013 ; DOI 10.1088/0264-9381/11/5/001.
- "By a purely local expansion of spacetime behind the spaceship and an opposite contraction in front of it, motion faster than the speed of light as seen by observers outside the disturbed region is possible."
- "However, just as it happens with wormholes, exotic matter will be needed in order to generate a distortion of spacetime like the one discussed here."

### B2. Pfenning & Ford 1997, Class. Quantum Grav. 14, 1743–1751 [P-arX]
- arXiv:gr-qc/9702026 ; DOI 10.1088/0264-9381/14/7/011. Quantum-inequality limits applied to Alcubierre.
- "It will be shown that the bubble wall thickness is on the order of only a few hundred Planck lengths."
- From the full text, on the needed negative energy: "This is a fantastic amount of negative energy, roughly ten orders of magnitude greater than the total mass of the entire visible universe."
- From the full text, the "ten orders of magnitude" sentence is tied to the bubble speed v_b (the energy scales with v_b).
- "The total energy required in the case of the same sized radius and ∆ = 1 meter would be on the order of a quarter of a solar mass, which would be more practical, yet still not attainable." (Condition, from the same opened PDF p. 10: this is a comparison for the same bubble radius with a hypothetical 1 m wall, not the estimate for the Planck-scale wall above, and the paper states it immediately after the proviso "If one can violate the quantum inequality restrictions".)

## Positive-energy claims (2020–2021)

### W1. Lentz 2021, "Breaking the Warp Barrier: Hyper-Fast Solitons in Einstein-Maxwell-Plasma Theory", Class. Quantum Grav. 38, 075015 [P-arX]
- arXiv:2006.07125 ; DOI 10.1088/1361-6382/abe692. The arXiv page has no journal-reference field; the publisher landing page (DOI) identifies the published article (Codex check 2). The published CQG text was not read [NF].
- Claim: "This paper overcomes this barrier by constructing a class of soliton solutions that are capable of superluminal motion and sourced by purely positive energy densities."
- Energy scale, same paper (full text): "the energy for a soliton of modest radius R = 100 m and shell thickness w = 1 m requiring Etot ∼ (few) × 10−1 M vs /c." The rendered PDF page 12 shows this as E_tot ∼ (few) × 10⁻¹ M⊙ v_s/c. Text extraction drops the ⊙ and the subscript; the controller confirmed it from a page image. So the energy scale, as printed, is a mass-equivalent that scales with the soliton speed v_s/c, for that specific soliton model and size.

### W2. Fell & Heisenberg 2021, Class. Quantum Grav. 38, 155020 (DOI 10.1088/1361-6382/ac0e47) [P-arX]
- arXiv:2104.06488.
- "a superluminal solitonic spacetime is presented that possesses positive semi-definite energy."
- "finding total energy requirements four orders of magnitude smaller than the solar mass."
- Caveat from the same paper's full text (pp. 13–15): the "positive semi-definite energy" refers to the Eulerian energy. The authors also state "it turns out the WEC is violated in compact regions within the energy distribution", that the configuration violates the SEC, and that "the full dominant energy condition is also violated". Their own number (Sec. 3.4): E_total ≈ 9.25 × 10⁴³ J versus the Sun's rest-mass energy ≈ 1.78 × 10⁴⁷ J, a ratio of 5.2 × 10⁻⁴ (about 3.3 orders), which is what the abstract's "four orders of magnitude" corresponds to in the paper's example.

### W3. Bobrick & Martire 2021, "Introducing Physical Warp Drives", Class. Quantum Grav. 38, 105009 (DOI 10.1088/1361-6382/abdf6e) [P-arX]
- arXiv:2102.06824.
- "We present the first general model for subluminal positive-energy, spherically symmetric warp drives".
- "Therefore, any warp drive requires propulsion."

## Rebuttal

### R1. Santiago, Schuster & Visser 2022, "Generic warp drives violate the null energy condition", Phys. Rev. D 105, 064038 [P-arX]
- arXiv:2105.03079 ; DOI 10.1103/PhysRevD.105.064038.
- "the WEC requires all timelike observers to see positive energy density."
- Wording note: the arXiv *abstract page* (v1 abstract) says "all physically reasonable warp drives will violate the null energy condition, and so also automatically violate the WEC, and both the strong and dominant energy conditions." The arXiv v2 PDF (25 Feb 2022, which states it closely resembles the version accepted at PRD) is more hedged and is the wording relied on here: "within the framework adopted by those three papers all physically reasonable warp drives will certainly violate the WEC, and both the strong and dominant energy conditions. Under plausible subsidiary conditions the null energy condition is also violated." So the WEC/SEC/DEC violation is within the framework of the three papers (the generic Natário class); the NEC violation is conditional on plausible subsidiary conditions.
- "the violation of the energy conditions, at least within the framework of standard general relativity, is unavoidable."
- Scope: the conclusion concerns the class of warp drives and the assumptions stated in the paper (framework of refs [1–3]; Appendix B treats drives beyond the generic Natário framework, not summarised here), within standard GR. Ref [2] is Bobrick–Martire (W3), so R1's criticism also covers W3. The APS DOI target returned HTTP 403 in check 2 (NOT OPENED); the arXiv copy was read.
- In the full text it names Lentz and Fell–Heisenberg among its refs [1–3]: "Lentz/Fell–Heisenberg zero-vorticity warp field [1, 3]". Its verdict on those refs: "Thus the claims made in references [1–3] are at best grossly incomplete, and in many key specific details, wrong."

## Later subluminal result

### S1. Fuchs, Helmerich, Bobrick, Sellers, Melcher & Martire 2024, Class. Quantum Grav. 41, 095013 [P-arX]
- arXiv:2405.02709 ; DOI 10.1088/1361-6382/ad26aa.
- "we present a solution for a constant-velocity subluminal warp drive that satisfies all of the energy conditions."
- "This study demonstrates that classic warp drive spacetimes can be made to satisfy the energy conditions by adding a regular matter shell with a positive ADM mass."
- Scale (full text): "For a shell with parameters: R1 = 10 m, R2 = 20 m, M = 4.49 × 1027 kg (2.365 Jupiter masses)". The exponent is 10^27; the extraction flattened the superscript.
- Scope: a particular constant-velocity solution (10 m / 20 m radii) at constant speed; the paper leaves a physical acceleration method open.
- Limit noted by the authors (full text): "Ultimately, the question of how to make physical and efficient acceleration is one of the foremost problems in warp drive research."

## Casimir "warp bubble" claim

### W4. White, Vera, Han, Bruccoleri & MacArthur 2021, "Worldline numerics applied to custom Casimir geometry generates unanticipated intersection with Alcubierre warp metric", Eur. Phys. J. C 81, 677 (open access, published 31 July 2021), DOI 10.1140/epjc/s10052-021-09484-z [P-W: opened via WebFetch, saved as src/white2021-epjc-webfetch.txt]
- Claim: "a micro/nano-scale structure has been discovered that predicts negative energy density distribution that closely matches requirements for the Alcubierre metric."
- Nature of evidence (the authors' own words): "these numerical analysis results were observed to be qualitatively quite similar to a two-dimensional representation of energy density requirements for the Alcubierre warp metric."
- Conclusion: "The qualitative correlation would suggest that a chip-scale experiment might be explored to attempt to measure a tiny signature illustrative of the presence of the conjectured phenomenon."
- Reading [I]: this is a numerical toy model (1 µm sphere in a 4 µm cylinder) with a *qualitative* resemblance and no measurement. It does not address the NEC result in R1 or the Pfenning–Ford energy scale in B2. Register as **speculative, untested**.

## Not opened [NF]
- White 2021 (W4): volume 81, article 677. The cloud-agent re-check opened the Springer open-access HTML, so the quotations and the 1 µm / 4 µm geometry no longer rest on the controller's WebFetch copy alone.
- Journal versions of B1, B2, W1–W3, R1, S1: not opened (arXiv wording only; APS DOI for R1 returned 403). The earlier roadmap/AG-04 statements above are internal cross-references, not sources.
- Replies from Lentz or Fell–Heisenberg to R1: not searched. UNKNOWN.

## Verdict for the register (controller, conservative)
1. **Superluminal warp:** R1 (peer-reviewed; read as arXiv v2) says refs [1–3] (W1–W3's group of papers) "only assert but do not prove" a set of observers who see nice physics, i.e. the co-moving Eulerian observers, while the WEC needs all timelike observers. R1 argues that, within the framework of those papers and standard GR, physically reasonable warp drives violate the WEC, SEC and DEC, and, under plausible subsidiary conditions, the NEC as well. W2's own full text agrees that the WEC and DEC are violated in compact regions of its configuration. Treat superluminal positive-energy warp as **contested and, on current evidence, not established** [I].
2. **Subluminal warp** with ordinary matter (S1) is claimed to meet all energy conditions. It needs a shell of about 2.4 Jupiter masses for a 10–20 m bubble, at constant speed; the paper gives no acceleration mechanism and calls acceleration an open problem. That is not a propulsion or anti-gravity method; it is a heavy shell moving inertially (W3: "any warp drive requires propulsion") [I].
3. **Energy scales:** the quoted sources give example estimates of about 5 × 10⁻⁴ solar-mass energy (9.25 × 10⁴³ J, the paper's own number; the abstract rounds it as "four orders of magnitude smaller") for one cited Fell–Heisenberg example (W2) and (few) × 10⁻¹ M⊙ × (v_s/c) for Lentz's R = 100 m, w = 1 m soliton (W1) [I]. These are examples from specific models; the sources do not establish that they bound the best available designs. They are far outside any lab or engineering scale.
4. **Modeling value:** medium for a two-engine check. The roadmap's GR item could numerically check the NEC along non-Eulerian observers for a published metric (for example Alcubierre or Fell–Heisenberg). The "Warp Factory" toolkit that S1's authors used is one candidate engine. Its license and availability were not checked. This needs James's install OK; nothing was installed [I].
