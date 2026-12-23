# Priority watchlist coverage — 2026-12-23

Morning IST web discovery pass. All 30 company-specific search queries were submitted; these are recorded search hits/indexes, not a comprehensive audit of every publication. Search template: `<company or alias> official AI research technical blog arxiv paper December 2026` (7-day preference, not a hard date filter). Broader queries returned incomplete result sets; individual queries filled missing organizations. No negative conclusion is justified by a missing hit. Not all arXiv affiliations were verified. Existing local worker produced 20 separate fresh metadata leads across nine sources at 09:24–09:27 IST; its status is not proof of expanded local coverage.

| Company | Discovery result | Source surfaced |
|---|---|---|
| OpenAI | Candidate; 22 Dec safety methodology | [Source](https://openai.com/index/openai-safety-cases-update/) |
| Anthropic | Candidate; 21 Dec alignment reports | [Source](https://www.anthropic.com/research/aligning-claude) |
| Google DeepMind | Candidate; 21 Dec announcement, 16 Dec technical paper; priority review below | [Source](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) |
| Microsoft | Research index located; no in-window research item confirmed in this pass | [Source](https://www.microsoft.com/en-us/research/blog/?research-area=all) |
| Meta | Publication index shows 18 Dec items; individual papers/affiliations not yet checked | [Source](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=1) |
| xAI | Official dated training-content summary (11 Dec), outside window; no fresh paper confirmed | [Source](https://media.x.ai/v1/website/public-summary-of-training-content-for-grok-1.6t-aeab7182.pdf) |
| Amazon Web Services | Amazon Science index found; AWS affiliation and dates need review | [Source](https://www.amazon.science/blog/) |
| Alibaba | Official Qwen overview; no fresh primary paper confirmed | [Source](https://www.alibabagroup.com/en-US/ai-governance/qwen) |
| DeepSeek | Official changelog found (14 Dec), outside window; no fresh research confirmed | [Source](https://api-docs.deepseek.com/updates/) |
| Mistral AI | 22 Dec research team announcement, not a research paper | [Source](https://mistral.ai/news/mistral-discovery/) |
| Cohere | Official research index found; publication dates not resolved | [Source](https://cohere.com/research) |
| Moonshot AI | Official research blog found; recent third-party model news not yet confirmed from primary announcement | [Source](https://www.kimi.com/en/blog/) |
| Thinking Machines Lab | Official news index; 14 Dec technical post outside window; no fresh paper verified | [Source](https://thinkingmachines.ai/news/) |
| Nvidia | Technical benchmark blog found; exact date and underlying submission require review | [Source](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-delivers-fastest-mlperf-v6-1-rl-training-on-nvidia-vera-rubin) |
| TSMC | Official publications index; 21 Dec third-party coverage not yet corroborated | [Source](https://research.tsmc.com/english/research/artificial-intelligence/publish-time-1.html) |
| AMD | 18 Dec technical post on million-token model context surfaced in ROCm index; candidate | [Source](https://rocm.blogs.amd.com/blog/archive.html) |
| Huawei | Official lab index; third-party arXiv affiliation lead 2612.31016 needs primary verification | [Source](https://huawei-csl.com/teams/ai/) |
| Cerebras | 16 Dec deployment announcement, not a paper; official blog index | [Source](https://www.cerebras.ai/blog) |
| CoreWeave | 21 Dec year-end engineering review, candidate; company-reported performance | [Source](https://coreweave.com/blog/coreweave-compute-in-2026-how-ai-teams-shipped-faster-cut-inference-costs-by-up-to-65-and-put-agents-to-work) |
| Databricks | 21 Dec model selection article / 17 Dec API announcement; not a peer-reviewed paper | [Source](https://www.databricks.com/blog/multi-ai-databricks-2026-models-and-how-to-choose) |
| Scale AI | 22 Dec Enterprise Atlas: Agentic Co. benchmark entry, candidate | [Source](https://labs.scale.com/) |
| Palantir Technologies | Official December release notes; no fresh research paper confirmed | [Source](https://www.palantir.com/docs/foundry/announcements) |
| Cognition | Official company page; no fresh paper confirmed | [Source](https://cognition.com/) |
| Perplexity | 21 Dec search API technical update and 16 Dec Hydra company paper; candidate | [Source](https://www.perplexity.ai/en-GB/hub/blog) |
| ElevenLabs | Official blog index found; no dated fresh research confirmed | [Source](https://elevenlabs.io/blog/page/1) |
| Waymo | Official research index; older 1 Dec arXiv paper lead (2612.02720) not verified against primary text | [Source](https://waymo.com/research/) |
| Helsing | Official newsroom; no fresh research confirmed | [Source](https://helsing.ai/newsroom?type=article) |
| Harvey | 17 Dec legal-agent evaluation benchmark announcement, candidate | [Source](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0) |
| Sierra | Official research index; 9 Dec joint report outside window; no fresh paper confirmed | [Source](https://research.sierra.ai/) |
| Lovable | 17 Dec mobile app product announcement; 11 Dec LovaBench technical blog outside window | [Source](https://lovable.dev/blog) |

## First editorial priority — agent security
**Candidate only: no publication approval.** Google DeepMind, Brunk et al., [company technical paper](https://deepmind.google/documents/63/SecurityOversightAgent.pdf), dated Dec 16, 2026; [release article](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) dated Dec 21 on page (feed says Dec 22). The 37-page paper's abstract, key findings, §6.3/Table 6.4 and §9.1 were inspected. Peer review not established. 

Proposed editorial angle: Why AI coding agents need a security checkpoint before taking real-world actions. Explain the combination of fixed rules, tracked session context and selective model judgment. For an original chart, show the three unweighted mean attack success rates across the Gray Swan challenge waves on Gemini 3.8 Flash: no runtime defense 1.287%; existing defenses 0.999%; existing defenses plus the oversight agent 0.445%. Table 6.4 covers 32 scenarios and 223,738 attempts on that model across all settings. The improvement is about 2.2-fold relative to existing defenses, not 2.9-fold (that uses the no-defense baseline). No claim of perfect protection: the design has probabilistic model checks and acknowledged scope limitations; on Gemini 4 Argon, differences were within sampling noise. Do not generalize these rates to every deployed agent. Source: paper §§6.3, 9.1. Additional complete-paper and underlying evaluation review required before rendering.

Secondary leads: OpenAI safety-case update, Anthropic alignment reports, Scale Agentic Co., Harvey LAB 2.0, Perplexity Hydra. Mistral's new lab is an announcement, not publication of a benchmark. Verify exact dates, technical sources and affiliations in a second pass; do not invent claims or reuse an unrelated illustration.
