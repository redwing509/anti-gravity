# Claims that only one reader could open

These quotations or figures were confirmed by only one reader (the controller and/or one checker). Codex check 2 and/or Claude check 3 could not reopen the live source (HTTP 403, login redirect, image-only PDF, or missing file). They should be treated as single-reader until an independent engine re-opens the source.

## RESEARCH-12 (equivalence-principle / shielding)

- **G1 Caputo 2006** (IAS full text): Majorana λ = 7×10⁻¹² and 2×10⁻¹²; Caputo's report of Unnikrishnan λ < 2×10⁻¹⁷ and of Eckhardt λ < 2×10⁻²¹; "11,000 minutes" wording. Controller re-opened via WebFetch on 3 Dec 2026 (`ag12-equivalence-principle-limits/src/webfetch-reopen-20261203.txt` on the box; not in this branch). Codex check 2 and Claude check 3 both got HTTP 403 from IAS.
- **G1b Eckhardt 1990** APS abstract: h ≤ 1.0×10⁻²¹ g⁻¹ cm² and "6 orders of magnitude". Controller WebFetch; Codex and Claude got APS 403.
- **G2 Unnikrishnan, Mohapatra & Gillies 2001** APS abstract: "lowest bound ever from a terrestrial experiment"; publication date 12 February 2001. Controller WebFetch; Codex and Claude got APS 403. The 2×10⁻¹⁷ figure is known only through Caputo, not from this abstract.

## RESEARCH-11 (warp energy conditions)

- **W4 White et al. 2021, Eur. Phys. J. C 81, 677**: the three quotations, the 1 µm sphere / 4 µm cylinder geometry, author list and 31 July 2021 date rest on the controller's WebFetch copy (`src/white2021-epjc-webfetch.txt` on the box). Claude check 3 got a Springer login redirect / 403 and could not reopen the live article.

## RESEARCH-03 slice 2 (EmDrive journal / NTRS 2014)

- **CEAS Space Journal 14, 31–44 (2022 issue), online 27 July 2021** body quotations (everything in S1 except the Crossref-confirmed abstract and citation data): 10 µN / three orders, 36 nN, 10 W vs 40–80 W, loaded Q values and Fig. 9/10 captions, thermal and screw-mount 20 µN passages, conclusion wording, Yang attribution. Controller WebFetch saved as `src/ceas2021-webfetch.txt`. Claude check 3 was redirected to a Springer login. Codex check 2 did reopen the Springer full text.
- **Conference predecessor wording** ("more than three orders of magnitude", unloaded Q ≈ 23,000): independently confirmed by Codex check 2 on the TU Dresden conference PDF; Claude check 3 did not reopen that PDF in its first pass (later given the URL).

## RESEARCH-08 supplementary (held local, not in this branch)

- S01 and S02 APS abstracts: controller WebFetch only; Codex and Claude got HTTP 403.
- S03 Quinn & Picard Nature abstract: Codex only; Claude got a login redirect.
- S04 Zenodo PDF details (brass rotor 142.4 g, −10.2 mg): Codex only; the PDF is image-only so Claude could not extract the strings.
This note is listed here only as context. The AG08 supplementary check stays local and is not part of this branch.
