# Leonardo operator guide

## What actually runs

Project-Leonardo-Worker is a Windows Task Scheduler job at limited privilege in the signed-in user session. Poll every 15 minutes. Start when available. Requires the PC to be awake, signed in, online and able to access GitHub through the existing credential manager. It wakes no computer and runs no cloud fallback. The first poll at or after 07:00 local time performs discovery. No per-request model billing. No browser publishing runs in the background.

Inspect with Get-ScheduledTaskInfo Project-Leonardo-Worker. Start-ScheduledTask Project-Leonardo-Worker runs a poll immediately. Disable-ScheduledTask Project-Leonardo-Worker pauses it. Re-run install.ps1 from this folder after reviewing code changes or if a runtime update moves Python or Git. Installation copies reviewed Python sources into the ignored .local/runner directory and starts a poll. The job does not run newly downloaded scripts. Local model routing uses the preinstalled qwen2.5:1.5b at loopback via Ollama, with review as the fallback. No OpenAI credentials needed.

The software checks the remote and current branch, fetches main, fast-forwards and reads all four control documents. A changed document fingerprint triggers an inbox refresh. The first five free-form items receive advisory routing. Unrecognized tasks and feedback require review. There is no unattended free-form code execution. The allowable TASKS.md syntax is a literal unchecked Markdown checkbox followed by run:kind and a new lowercase identifier. For example:

    - [ ] run:verify day-one-v3

- discover checks daily source coverage. Daily discovery is independent of this checkbox.
- verify checks the local Day 1 files, exact reviewed copy, media hashes, ZIP, PNG dimensions and full FFmpeg decode.
- brief creates discovery/shortlist.json from the newest issue of the discovery ledger.
- mix creates the ten-commission rotation. Changing the visual brief requires a reviewed implementation update.

Read automation/state.json for durable job receipts. A new ID requests another run. Checking off a completed row is safe. Separate Git index for reports, no force push. If main advances concurrently, the push fails and the next poll reads fresh state. Local commits ahead of main, conflicts, missing credentials and runtime updates require reconciliation. See .local/worker.log for rotating errors and timestamps. Never commit that folder.

## Source checks

[arXiv API usage](https://info.arxiv.org/help/api/tou.html) limits legacy requests to one per three seconds. The worker uses one arXiv query, sequential retries, and a delay before a PDF download. Other feeds include Nature Machine Intelligence, Crossref proceedings and reports, MIT News, MIT Technology Review, DeepMind, Microsoft Research and OpenAI. Source URLs are in discovery.py. The feeds are a bounded sample. Metadata, lab announcements and Crossref report types do not imply peer review, publisher credibility or support for a claim.

The rolling seven-day filter excludes future dates. Priority uses 24 hours, then seven days. Date-only metadata is approximate. The worker matches canonical URLs, arXiv IDs without version suffixes and normalized titles. Review near-duplicates and corrected versions manually. One new arXiv paper per discovery batch can be indexed locally with pypdf. An index is not an editorial read. A human or supervised research session must check the source, methods, baselines, confidence, conflicts, version history and limitations. See FIELD-NOTES.md.

## Release gate

MANIFEST.json contains exact copy and media hashes. The separate local .local/destinations.json binds accounts without publishing session details. The Reel and carousel share caption copy but have distinct media. Match both to the owner’s approval. Do not use a GitHub comment as automatic authorization.

1. Check final mobile composition, permissions, linked source versions and rights. Obtain explicit approval per destination. Generate the local digest with python release.py version FORMAT ACCOUNT using the exact stable account identifier. Formats are linkedin, x, threads, carousel and reel.
2. Only after those checks, record the digest as version and the identifier as account in .local/approval.json, together with owner, rights and preview set to true. The flags are operator attestations, not independent proof. Run python release.py reserve FORMAT ACCOUNT. Save the resulting token locally. A changed package requires a new review.
3. Use the authorized native composer manually. Do not repeat a send after an ambiguous outcome. Keep the reservation and reconcile against actual history. A SQLite transaction blocks repeat reservations per story, account and format and repeated identical packages within that format. Back up the private ledger. It cannot prevent unrelated manual posts.
4. After confirming the live post and author, use python release.py receipt TOKEN CANONICAL_URL. This validates URL syntax and uniqueness only. Record the verified public URL in PROGRESS.md. For X use the thread root and separately record every reply URL. Never infer success from the absence of an error. No API publishing capability is claimed.

Run python test_leonardo.py -v for offline checks. Use a normal interpreter without optimization. Day 1 tests need the original files. No test sends a live post.

## References

[Codex noninteractive execution](https://developers.openai.com/codex/noninteractive/) · [Windows Task Scheduler](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-create) · [Windows font rights](https://learn.microsoft.com/en-us/typography/fonts/font-faq) · [Kokoro model](https://huggingface.co/hexgrad/Kokoro-82M) · [Voice files](https://huggingface.co/hexgrad/Kokoro-82M/tree/main/voices).
