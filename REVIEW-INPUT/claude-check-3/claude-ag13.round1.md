VERDICT: FAIL

Must-fix:
1. S2, line 38, "Adds over the archived abstract". The sentence then quotes the Cannae LLC sentence and the "quantum vacuum virtual plasma" sentence. I opened the live NTRS citation page (ntrs.nasa.gov/citations/20140006052), and both sentences appear there word for word, in the abstract shown on the citation page. FIXES-r2 item 6 also says Codex confirmed that "the NASA quotes appear in the archived and live abstracts." So these sentences add nothing over the abstract, and the draft contradicts its own fix log. Fix: drop "adds over", or say exactly which archived copy lacks them.

2. S2, lines 37 and 39, "whether a separate full conference paper exists or is available is left open". The draft's own source S1 cites that paper as ref [22]: "Brady, D., White, H., March, P., Lawrence, J., Davies, F.: Anomalous thrust production from an RF test device measured on a low-thrust torsion pendulum. In: 50th AIAA/ASME/SAE/ASEE Joint Propulsion Conference, AIAA 2014–4029 (2014)". The NTRS citation page also gives the conference (JPC, Cleveland OH, 28–30 July 2014), publication date 28 July 2014, report number JSC-CN-30345, and a "See Also" record 20140009930 with the same title. Fix: say a full AIAA paper (AIAA 2014-4029) is cited in S1 but was not opened. Leaving its existence "open" ignores evidence already in hand. Separately, line 37's "there is no longer text in this NTRS file" is garbled. It should say something like "this NTRS file has no further text beyond the one-page abstract."

3. S1, line 24, "[the two Q values] are different quantities and do not contradict each other" and "The Fig. 9 caption settles which kind of Q these are". The caption does show the journal values are loaded Q. But "do not contradict" goes too far. Loaded and unloaded Q are related by Qu = QL(1+β). At the tuned 1914 MHz peak the paper reports S11 of −45 dB, which means near-critical coupling (β ≈ 1), so Qu should be about 2 × 477 ≈ 950, not about 23,000. A factor-of-roughly-50 gap is not explained by the loaded/unloaded label alone. Also, the paper does not say how the conference figure was obtained (measured or simulated). Fix: narrow it to "different quantities; the label difference alone does not account for the gap; the reason is not stated in S1".

4. S1, line 14, "So Hermes was quoting the journal, not inventing the phrase." This claims to know Hermes's source. The sources only show that the phrase appears word for word in the journal abstract. I confirmed that through Crossref's copy of the abstract, since the Springer page itself would not open for me. Fix: "the phrase appears verbatim in the journal abstract, so it is not invented; Hermes's actual source is not established."

5. Line 24, "(conference-version figures confirmed)" and "checked present in RESEARCH-03.md". Neither the conference PDF nor any RESEARCH-03.md exists anywhere under /workspace/anti-gravity-research; the only file matching that name is this draft. So three claims cannot be checked from this folder:
   - "more than three orders of magnitude" (line 13)
   - "unloaded Qu factor of approximately 23,000" (line 24)
   - the "Gaps to carry forward" reference (line 4)

   Either supply the file or path, or tag these as resting on the controller only and not re-verified.

6. Line 12, "(Codex check 2 re-opened the Springer full text and the NASA PDFs and confirmed the quotes below.)" This misstates FIXES-r2. Item 6 only says Codex confirmed the NASA quotes appear in the abstracts. Nothing in FIXES-r2 records Codex re-opening the Springer full text, and the plural "NASA PDFs" doesn't match the single NTRS file. The note is also placed above the journal-versus-conference quotes, which are not NASA quotes. Fix: restate exactly what FIXES-r2 records, and put it in S2.

Nits:
- Line 4: the date (30 Nov 2026) was not updated, although FIXES-r2 says fixes were applied 3 Dec 2026.
- Line 39: "S1 shows that a thermal-mechanical artifact of similar size can arise." S1's 20 µN is compared with White et al.'s expected about 10 µN (and 1 µN/W), not with Brady's 30–50 µN in air. Say "similar to the White et al. expectation (S1's comparison)". The same paragraph also says the quantum-vacuum point twice.
- Line 42, "loaded Q (430–477)": that is only the TM212 and TE312 peaks. The full measured loaded-Q range in Fig. 9 is 330–741. Label which peaks are meant.
- Line 42: the register paraphrase "below the classical-radiation force equivalent" is fine. S1's Section 5 is softer: "on the order of or below the photon thrust limit". Consider noting that.
- Line 30, "large vacuum chamber": the source says "large stainless-steel vacuum chamber" in Section 4.1 and "sufficiently large vacuum chamber" in the conclusion. That's fine, but it isn't in quote marks, so it's acceptable as a paraphrase only.
- Line 37, "PDF metadata created 23 Jan 2014": I couldn't check this, because my reader showed page text only. I did confirm the other details: a one-page extended abstract, about 11.9 KB, HTTP 200.
- S2 could add the publication date (28 July 2014) and the conference.
- Line 6, [P-W] tag: note that today WebFetch also got a Springer login redirect (see "Could not open").

Verified OK:
- **NTRS PDF, read directly:** title, author order, "ambient atmospheric pressure", "Thrust was observed on both test articles" (plus the "null" article), the Cannae sentence, and the quantum-vacuum sentence.
- **CEAS saved text plus Crossref:**
  - Every quote and number in S1 matches the saved full text word for word: the abstract, the conclusion, 10 µN / three orders, 36 nN, the 10 W versus 40–80 W power sentence, TM212 / 1943 MHz / 430 / 7123, 1914 MHz / −45 dB / 477 / TE312, the Fig. 9 caption (741 / 477 / 430 / 330), the thermal paragraph, 20 µN with screws, the orientation consistency-check line, the Fig. 10 caption, and Yang ref [20] (J. Propuls. Technol. 37(2), 362–371, 2016).
  - White ref [3]: J. Propuls. Power 33(4), 830–841 (2017).
  - Crossref confirms vol. 14, issue 1, pp. 31–44, 2022 issue, online 27 July 2021, and the abstract's last sentence.
- **Arithmetic [I]:**
  - 11 W / c = 36.69 nN ✓.
  - 10 µN / 36 nN = 277.8 → 278 ✓.
  - log10(277.8) = 2.44 ✓.
  - The distinction between the two denominators is drawn correctly.

Could not open:
- https://link.springer.com/article/10.1007/s12567-021-00385-1 and its /content/pdf/ and /fulltext.html forms: all gave a 303 redirect to idp.springer.com login. Europe PMC returned 403, and the PMC link led only to a search page. The Crossref API worked for the abstract and bibliographic data only. So every quote from the CEAS body (everything in S1 except the abstract and citation data) rests on a single saved reading, src/ceas2021-webfetch.txt, plus Codex's reported check. I checked them against that saved text, not the live page.
- The conference PDF, and RESEARCH-03.md, which is not in the workspace. The "more than three orders" and "Qu ≈ 23,000" claims rest only on the controller.
- J. Propuls. Power 33(4) (White et al. 2017), J. Propuls. Technol. 37(2) (Yang 2016) and AIAA 2014-4029: not opened. The draft correctly marks the first two as not opened. AIAA 2014-4029 is not mentioned in the draft at all (must-fix 2).
