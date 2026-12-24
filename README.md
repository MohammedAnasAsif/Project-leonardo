# Project Leonardo

Research-first AI media production: accurate explanations of significant AI research in premium editorial formats.

## Leonardo Bridge
This repository is the shared collaboration surface for ChatGPT (research, editorial direction, QA) and Codex (implementation, rendering, browser-enabled publishing). It is **not** a direct chat-to-chat connection.

Start with [AGENTS.md](AGENTS.md), then [BRAND.md](BRAND.md), [TASKS.md](TASKS.md), and [PROGRESS.md](PROGRESS.md).

## Operating rules
- No social publishing, scheduling, or spending without Anas's explicit approval.
- Do not commit passwords, session cookies, access tokens, unpublished personal details, or browser profiles.
- Keep this work isolated from GTA-CLIPPING and other projects.
- Cite primary research and check claims against original methods, baselines, and limitations.
- Store small editorial artifacts in Git; keep large media local or in approved artifact storage, sharing links in progress notes.

## Daily radar
`radar.py` checks company feeds and sitemaps, arXiv, release notes for ChatGPT, Claude, Gemini, Copilot, DeepSeek, Mistral and Grok, the wording of nine company AI policies, US, UK and EU government news, and OpenAI's model shutdown table. It ranks what is new. Public contract searches are kept outside this repository. It runs on GitHub Actions each morning, so no PC has to be on, and costs nothing on a public repository.

- **Read [radar/latest.md](radar/latest.md) first** when choosing a story. It also logs what was read for each of the 30 watchlist companies.
- Every entry is an unverified lead. AGENTS.md, REVIEW.md and the claims rules still apply before anything is made or published.
- It adds to `discovery.py` and the Windows worker. It does not change or replace them.
