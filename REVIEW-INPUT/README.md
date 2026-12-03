# Review inputs for Anti-Gravity units 10–15 (branch `review/ag10-15-r3`)

This folder is for an independent citation re-check of the six literature drafts under `docs/`. It is not a pull request and is not for merge.

Contents:

- `codex-check-2-SUMMARY.md` — Codex audit of the pre-fix drafts (30 Nov 2026). All seven items (the six units plus the AG08 supplementary, which is not on this branch) were marked NEEDS-FIX. Those fixes were applied; see each unit's `docs/RESEARCH-*-data/FIXES-r2.md` (Round 2 and Round 3 sections).
- `claude-check-3/` — Claude check 3 of the fixed drafts (3 Dec 2026), including first-pass FAILs and later PASS WITH NITS rounds. Final rounds: `claude2-ag10.md` … `claude2-ag13.md` (PASS WITH NITS); `claude3-ag14.md` and `claude3-ag15.md` (PASS WITH NITS). Earlier files are the failed first (and, for 14/15, second) passes.
- `SINGLE-READER-CLAIMS.md` — quotations and figures that only one reader could open.

A Codex re-check of the round-3 wording was queued as `codex-review-20261203-ag10-15-r3` but had not run when this branch was pushed (usage gate, and a PATH fault in the `cbq` loop that was fixed separately). This branch is the stand-in review package.

Do not add or commit PDFs. Saved source extracts stay on the box under `/workspace/anti-gravity-research/*/src/` and are not in this repository.
