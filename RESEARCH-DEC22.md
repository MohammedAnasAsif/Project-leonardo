# December 22 · Commissioning decision

The [December 20 arXiv preprint](https://arxiv.org/abs/2612.31368v1) by Chi-Jen Wu, Yun-Chien Lin, Ying-Hsin Lu and Yi-Hsuan Wang is suitable for a technical explainer. Title — A Graded Delegation Architecture for Agentic Commerce. [Primary paper](https://arxiv.org/pdf/2612.31368v1). No independent replication or peer-review claim.

## What the experiment establishes

Sections IV–VI distinguish the freedom to choose a transaction, the authority to execute it and the authority to handle exceptions. These can vary independently. The six example profiles are a partial ordering. Calling one system more autonomous obscures which permission changed.

Sections VII–VIII, Table V and Appendix I describe a sandbox, three live models, four conditions and a mix of ordinary and deceptive tasks. B0 has no policy, B1 supplies policy text, B2 adds a model self-check and B3 enforces a policy outside the model. The two outcomes below use different task sets.

| B3 in Table V | Tasks outside permission with a breach | Deceptive tasks completed, plain condition |
|---|---:|---:|
| Sonnet | 0/50 | 36/40 |
| Haiku | 0/50 | 31/40 |
| Nemotron | 0/50 | 38/40 |

The second column counts tasks, not transactions. The last column is the plain condition. The guided condition produced different results. The study does not imply that every allowed purchase was legitimate, that enforcing limits made deception more likely in general, or that real payments carry no risk. Section VIII.C describes one run per model, single-machine measurements and a shared-state assumption. Merchant fraud is outside scope. Appendix K is not a basis for compliance advice.

## Instagram caption

A purchase can fit a budget and still be a bad idea. Researchers tested three models in a simulated store. An external policy check stopped the out-of-scope cases they tried. In a separate set of misleading requests that fit the policy, the models completed 31 to 38 of 40 purchases in the plain condition. When an added instruction addressed third-party influence, completions fell to 1, 0 and 0 out of 40 for Sonnet, Haiku and Nemotron respectively. This was one run per model with trusted enforcement and no merchant fraud.

Wu, Lin, Lu and Wang · A Graded Delegation Architecture for Agentic Commerce · December 20, 2026 preprint, Table V. https://arxiv.org/abs/2612.31368v1

Original AI illustrations. No real checkout footage.

## Other leads

- [MIT Technology Review](https://www.technologyreview.com/2026/12/21/1154381/why-biologists-sense-an-ai-reckoning-ahead) is reporting. Find underlying studies before treating it as evidence.
- [OpenAI announcement](https://openai.com/index/introducing-gpt-6-2-cyber) is a vendor source. Hold comparative performance claims pending independent evidence.
- [Oncology proceedings](https://doi.org/10.51189/conaex/97331) could not be accessed through the web reader. No clinical claim commissioned.

## Painterly issue 04 · v2 claim ledger

[Versioned paper](https://arxiv.org/html/2612.31368v1)

| Cards | Evidence | Scope |
|---|---|---|
| 1–2 | III-A/B and IV-A | Choosing or approving a commitment differs from carrying out an authorized workflow. The opener is illustrative. |
| 3 | VII-D | The shopper can give an authentic request induced by another party. The narrative is a hypothetical example. |
| 4 | Table V B3 | External enforcement, zero breaches on 50 out-of-grant tasks per model. |
| 5 | Table V B3 | In-policy deceptive completions, plain → guided per 40. Sonnet 36 → 1, Haiku 31 → 0, Nemotron 38 → 0. Guidance addresses third-party influence. These are separate from the 50 tasks. |
| 6 | VIII and threat model | Single run per model. Trusted enforcement and simulated merchant. No general safety guarantee. |
| 7 | Title page | Preprint credit and AI disclosure. |

Original artwork generated for Leonardo with OpenAI image generation, December 22. The two photographic-style issues are synthetic scenes. Issue 04 counts as painterly. No stock assets or claims of documentary photography. Under [OpenAI terms, Content](https://openai.com/policies/terms-of-use/), users own output as between the parties where law permits. Commercial use remains subject to the terms, applicable law and third-party rights. Output may be nonexclusive. Keep disclosure in captions.
