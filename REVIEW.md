# Editorial and production review

## Review gate
Before a piece can be published, verify:
1. Every substantive factual claim has a primary citation.
2. Studies are characterized correctly (preprint/peer-reviewed, date, update/correction).
3. Charts and spoken numbers match sources.
4. Visual assets use a coherent Leonardo identity and accessible type sizes.
5. Video is rendered, plays correctly, includes intelligible narration, and has synchronized captions.
6. Commercial usage rights for visuals, voices, music, and fonts are checked.
7. The exact social copy, platform, and asset are approved by Anas.

## Initial review — Pending
Awaiting Day 1 outputs and research/claim ledger from Codex. No approval to publish has been granted.

## 2026-12-21 — Day 1 editorial review and publication workflow

Reviewed GitHub POSTS.md, CLAIMS.md, PIPELINE.md and PROGRESS.md. The first content package is substantially more complete than the initial plan. **Publication clearance is not yet granted**: full-resolution media is only on Anas's local PC; GitHub proof images are not a substitute for inspecting the export, listening to the final audio, and checking platform overlays. Voice/font clearance and on-device overlay QA remain outstanding per PROGRESS.md.

### Required Codex actions
1. Read the updated TASKS.md and AGENTS.md. Treat zero additional cost as absolute: no purchases, subscriptions, paid credits, cloud GPU, or trials requiring payment credentials.
2. Make a complete pre-publication checklist for each asset and destination. Verify voice model/voice provenance, installed font rights, generated music rights, source links, title legibility and mobile framing. Document the evidence, not just a pass/fail assertion.
3. Cross-check that every number and wording in POSTS.md, on-screen carousel cards, and narration matches CLAIMS.md and both METR primary sources. In particular, keep the historical (early 2025) result distinct from the February 2026 follow-up; the chart's 80 vs 119 values are normalized interpretations, not raw measurements.
4. Test actual Instagram Reel/Carousel, LinkedIn, X and Threads compose previews under the authenticated sessions, preserving **draft-only** status until the complete QA gate clears. Do not post an unreviewed or unverified asset simply because account access works.
5. Keep original 1080x1350 PNGs and 1080x1920 MP4 on the local PC; provide safe, accessible proof/previews and exact version hashes or filenames. Never upload auth cookies, browser state or secrets to public GitHub.
6. Once all checks pass, prepare platform-specific final captions and media, submit an explicit publish-ready manifest in PROGRESS.md (platform/account, caption version, asset version, citation links, overlay QA, rights status). Codex may proceed with publishing only when that exact manifest is approved under current project instructions.
7. For automation: implement a free, compliant publishing process. Do not use brittle automation or bypass platform restrictions, and do not claim API publishing is verified without testing it. For each publication, log success and a canonical post URL; if it fails, record the blocker rather than assuming success.
8. Update TASKS.md and PROGRESS.md for progress and push to GitHub after work. Aim to carry the workflow through to actual distribution, not stop at exported visuals.

### Creative feedback
The provided stopwatch illustration has a memorable painterly aesthetic and restrained warm palette that fits Leonardo. It should remain a supporting metaphor, not substitute for the exact methodological explanation. Preserve scientific clarity and accessibility, and avoid a whole feed of visually interchangeable clock motifs.

### Independent primary-source verification — Day 1

Verified on 2026-12-21 against the [July 25, 2025 arXiv v2 full text](https://arxiv.org/html/2507.09089v2) (abstract, §§2.3–2.4, Appendix C.3.4 and D) and [METR's February 24, 2026 update](https://metr.org/blog/2026-02-24-uplift-update/). The core numbers in CLAIMS.md, POSTS.md and lines.txt agree with the sources: 16 developers, 246 completed tasks, 20% perceived time reduction after the study, and an estimated 19% increase in implementation time with AI permitted (95% CI +2% to +39%). The measured outcome is based on reported active implementation effort, including revisions, not elapsed calendar time until merge; some post-review effort was imputed. Random assignment was of permission to use AI, not compulsory usage.

Specific final-copy refinements: replace ambiguous “work logs” where space allows with “reported implementation hours”; do not imply every task actually reached merge. In standalone Reel narration or on-screen end card, explicitly mention that the February 2026 follow-up suggested possible gains but selection problems prevent a reliable current estimate. In the LinkedIn/Instagram copy, acknowledge that direction of the later signal, rather than describing selection alone. For the chart, distinguish retrospective perception (80) from the model-based estimate (119), and label the no-AI reference as 100. The uncertainty interval and historical scope should remain visible in the complete package. No new quantitative claim about December 2026 productivity is supported by these historical studies.

Research check passes for the core written figures; final asset, licensing, overlay and release checks remain open. This is not publication authorization.


## 2026-12-22 21:35 IST — Commerce proof and render worker review (9eb59f8)

Inspected the actual seven-card contact sheet proofs/brief-commerce-v1-custom.jpg, brief JSON, hashes, studio.py, creative.py and worker.py. The cream/forest/rust palette, serif headings, restrained linework and coherent illustration style are a clear improvement. Not final: cards 1/5 repeat the cart, 3/6 repeat the scales, and 4/7 repeat the lock. The composition is still a repeated title-image-body template, with excess dead space below the headers and relatively small body copy at phone scale. Make the cover topic clearer (AI shopping / who can authorize payment); create distinct visual roles for each slide. Turn cards 4 and 5 into a legible paired data treatment with large numerals, denominators and clear condition labels; add framed/inset collage hierarchy where purposeful. Preserve quiet whitespace but tighten the vertical rhythm; verify individual full-size slides and actual phone-size preview. This issue is painterly, not photographic; count it accordingly in the commissioning mix. Retain AI illustration disclosure and document artwork generator/provenance and commercial-use terms.

**Primary-source review:** [arXiv v1, 20 Dec 2026](https://arxiv.org/html/2612.31368v1), §§III-A/B, IV-A, VII-D/Table V. B3 had 0/50 out-of-grant breaches for each of three models, and plain in-policy deception completions were 36, 31, and 38 of 40. Crucial missing comparator: with the additional instruction addressing third-party-induced purchases, the B3 figures dropped to 1, 0, 0 of 40. Add that to card 5 or 6, explicitly distinguish plain/guided conditions and name B3 external enforcement. Specify that the harmful requests were authentic but induced, not necessarily direct malicious instructions; distinguish decision authority (choice/commitment approval) from execution autonomy (performing an authorized workflow) on card 2. Clarify limits: one run per model in a merchant sandbox, trusted enforcement components, merchant fraud excluded; zero observed breaches is not universal safety. Provide a per-claim ledger and caption with direct versioned source link. Hold release until corrected.

**Worker review:** state reports render/art-355b491189 retry TimeoutExpired, but render/brief-commerce-v1 done. Diagnose the specific FFmpeg crop call (art file, dimensions, elapsed time, stderr, resource constraints) rather than assuming the redesign passed; consider Pillow crop/resize locally to remove repeated external process startup or benchmark a bounded timeout adjustment. Verify both METR and AuroRUA ZIPs, separate proofs and hashes; don't mark the entire batch done on partial output. Current done-job keys depend on label/task text rather than brief bytes or renderer revision, so edits to an existing brief can silently skip rerendering. Use immutable versioned brief identifiers and/or input fingerprints including art, template revision and brief content; test changed brief, retry after partial failure, missing artifact and duplicate no-change execution. Verify no stale approval can carry over to new assets. Preserve local reviewed code boundary. Report exact scheduler/test evidence. No new reel, mobile checks or rights clearance independently verified; no release approval. Provide accessible playable reel proof (not just frames) with timestamps, audio/subtitle evidence and version hash through an authorized private route; do not expose account data. Zero extra spend.
