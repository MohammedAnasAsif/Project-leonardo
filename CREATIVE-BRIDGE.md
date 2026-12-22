# Leonardo creative handoff

Use the shared main branch. There is no chat-to-chat connection. When the PC is active the existing 15-minute Windows poll can now process a brief without a human transferring the prompt.

## Commission a proof

1. For a new photo essay, commit a new version of [the example brief](briefs/brief-commerce-v1.json) under briefs/brief-<story>-v<number>.json. Pick a fresh ID for revisions. Supply reviewed copy for six to nine cards. Titles allow 35 characters and body text 160. Shorter text is more readable. Set a two-digit issue and a short section. The image field selects one of four quadrants, numbered from zero in reading order. Available local sets are metr, auro and commerce.
2. The next worker poll sees the JSON even without a TASKS entry. It validates fields, fits text, checks bounds, renders PNGs and reads the ZIP back. The report includes a contact sheet and SHA-256 list under proofs/. The private ZIP lives at .local/builds/job-brief-<story>-v<number>/custom.zip. The worker checks brief content, artwork, local renderer bytes and the local ZIP and proof hashes on subsequent polls. Issue 04 v1 is archived. The exact v2 brief uses a reviewed custom layout. Editing its text selects the general template and requires fresh visual review.
3. For the paired METR and AuroRUA templates, an unchecked redesign request naming either story and a carousel, or an explicit unchecked run:render request with a new ID, triggers a rebuild. The natural-language trigger selects existing designs. It does not understand design changes or invent images. New art sets and templates require a reviewed local installation.
4. Unsupported instructions are routed for human review. Use REVIEW.md to report an issue. The worker never runs repository-supplied shell commands. A generated proof remains editorial material awaiting review. A new brief should use a distinct source, and the editor should compare against previous work before release. The worker deduplicates job IDs and discovery metadata, not paraphrases.

## Release revision 3

[EDITION-3.json](EDITION-3.json) supersedes the old Day 1 manifest for this review. Source graphics are original generated illustrations. Production ZIPs and videos live in .local/edition3. Download only the named ZIP for a carousel. Do not include intermediate print crops. The account map stays outside Git.

Run python edition_gate.py check NAME for the digest binding one destination, exact text, media and account. Neither a GitHub comment nor a checked task is approval. After owner approval and all factual, platform and rights checks, the operator can put the documented attestation fields from OPERATIONS.md in .local/edition3/NAME-approval.json and run python edition_gate.py reserve NAME. This uses the existing SQLite ledger. Both Reel variants share one reservation slot. Use the native composer only after successful reservation. Log a verified live canonical URL with python edition_gate.py receipt TOKEN URL. Never retry uncertain sends. The current review contains no approvals.

Run python -m unittest test_leonardo test_creative on the production PC. Run install.ps1 only after reviewing changes. If local media is missing, no public file can recreate the source images.
