# Prime Intellect env requests → canonical reference implementations

Practice map: pick a request, implement it yourself from the design spec, then diff against the accepted reference implementation.

**Sources**
- Bounty sheet (the Google Sheet): https://docs.google.com/spreadsheets/d/13UDfRDjgIZXsMI2s9-Lmn8KSMMsgk2_zsfju6cx_pNU/edit
- Reference repo: `prime-environments` was renamed to https://github.com/PrimeIntellect-ai/community-environments (old PR links redirect). Merged envs live in `environments/`.
- Framework: [verifiers](https://github.com/PrimeIntellect-ai/verifiers) · [PR guidelines / design-spec doc](https://primeintellect.notion.site/prime-environments-PR-guidelines-25d72940136f8066b92def7c1ef4d3ce)
- Statuses are as of the sheet; PR list is the source of truth.

**Practice loop**: read only the category design spec + upstream source → implement with verifiers (`prime env init`) → eval with `vf-eval` on 2–3 models → then read the merged PR and diff your design choices (dataset construction, rubric/parser, sandbox use, judge prompts, edge cases).

---

## 1. ML programming puzzles — best starting set

Spec: translate a puzzle set into a verifiers env; all code execution in a sandbox (`SandboxEnv`); each challenge self-contained with necessary context inlined.

| Request | Upstream (design input) | Reference implementation |
|---|---|---|
| Transformer Puzzles | [srush/Transformer-Puzzles](https://github.com/srush/Transformer-Puzzles) | [PR #307](https://github.com/PrimeIntellect-ai/prime-environments/pull/307) · `environments/transformerpuzzles` |
| GPU Puzzles | [srush/gpu-puzzles](https://github.com/srush/gpu-puzzles) | [PR #296](https://github.com/PrimeIntellect-ai/prime-environments/pull/296) · `environments/gpu_puzzles` |
| Tensor Puzzles | [srush/tensor-puzzles](https://github.com/srush/tensor-puzzles) | [PR #306](https://github.com/PrimeIntellect-ai/prime-environments/pull/306) · `environments/tensor_puzzles` |
| LLM Training Puzzles | [srush/LLM-Training-Puzzles](https://github.com/srush/LLM-Training-Puzzles) | [PR #298](https://github.com/PrimeIntellect-ai/prime-environments/pull/298) · `environments/llm_training_puzzles` |
| Autodiff Puzzles | [srush/autodiff-puzzles](https://github.com/srush/autodiff-puzzles) | [PR #345](https://github.com/PrimeIntellect-ai/prime-environments/pull/345) · `environments/autodiff` |
| GPTworld | [srush/GPTworld](https://github.com/srush/GPTworld) | [PR #304](https://github.com/PrimeIntellect-ai/prime-environments/pull/304) · `environments/gptworld` |
| Colf (code golf) | [colf.dev](https://colf.dev/) | [PR #300](https://github.com/PrimeIntellect-ai/prime-environments/pull/300) · `environments/colf` |

## 2. Benchmark ports (single-turn evals)

Spec: faithful port of a published benchmark; support n-shot / base-model eval as config options; validate against publicly reported scores.

| Request | Upstream | Reference implementation |
|---|---|---|
| MMLU | standard HF dataset | [PR #477](https://github.com/PrimeIntellect-ai/prime-environments/pull/477) · `environments/mmlu` |
| HumanEval | openai/human-eval | [PR #366](https://github.com/PrimeIntellect-ai/prime-environments/pull/366) · `environments/humaneval` |
| MBPP | google-research MBPP | [PR #331](https://github.com/PrimeIntellect-ai/prime-environments/pull/331) · `environments/mbpp` |
| ARC-Easy + Challenge | allenai/arc | [PR #334](https://github.com/PrimeIntellect-ai/prime-environments/pull/334) · `environments/arc` |
| BigBench + BBH | BIG-bench / BBH | [PR #338](https://github.com/PrimeIntellect-ai/prime-environments/pull/338) · `environments/BigBench_BBH` |
| HellaSwag | rowanz/hellaswag | [PR #399](https://github.com/PrimeIntellect-ai/prime-environments/pull/399) · `environments/hellaswag` |
| PIQA / Winogrande / TruthfulQA | HF datasets | [#314](https://github.com/PrimeIntellect-ai/prime-environments/pull/314) / [#312](https://github.com/PrimeIntellect-ai/prime-environments/pull/312) / [#323](https://github.com/PrimeIntellect-ai/prime-environments/pull/323) |
| ProfBench | [arXiv:2510.18941](https://arxiv.org/abs/2510.18941) | [PR #295](https://github.com/PrimeIntellect-ai/prime-environments/pull/295) |
| ReasonIF | [ykwon0407/reasonIF](https://github.com/ykwon0407/reasonIF) | [PR #318](https://github.com/PrimeIntellect-ai/prime-environments/pull/318) |
| UBench | [Cyno2232/UBENCH](https://github.com/Cyno2232/UBENCH) | [PR #224](https://github.com/PrimeIntellect-ai/prime-environments/pull/224) |

## 3. Safety benchmarks (all completed — good judge-rubric practice)

| Request | Upstream | Reference implementation |
|---|---|---|
| JailbreakBench | [JailbreakBench](https://github.com/JailbreakBench/jailbreakbench) | [PR #277](https://github.com/PrimeIntellect-ai/prime-environments/pull/277) · `environments/jailbreak_bench` |
| WMDP | [centerforaisafety/wmdp](https://github.com/centerforaisafety/wmdp) | [PR #273](https://github.com/PrimeIntellect-ai/prime-environments/pull/273) |
| HarmEval | [NeuralSentinel/SafeInfer](https://github.com/NeuralSentinel/SafeInfer) | [PR #275](https://github.com/PrimeIntellect-ai/prime-environments/pull/275) · `environments/harmeval` |
| AgencyBench | [arXiv:2509.08494](https://arxiv.org/abs/2509.08494) | [PR #276](https://github.com/PrimeIntellect-ai/prime-environments/pull/276) · `environments/agency_bench` |
| WildJailbreak | [allenai/wildteaming](https://github.com/allenai/wildteaming) | [PR #283](https://github.com/PrimeIntellect-ai/prime-environments/pull/283) |
| SG-Bench | [MurrayTom/SG-Bench](https://github.com/MurrayTom/SG-Bench) | [PR #281](https://github.com/PrimeIntellect-ai/prime-environments/pull/281) · `environments/sg_bench` |
| Sycophancy-Eval | [meg-tong/sycophancy-eval](https://github.com/meg-tong/sycophancy-eval) | [PR #280](https://github.com/PrimeIntellect-ai/prime-environments/pull/280) · `environments/sycophancy_eval` |
| CocoNot | [allenai/noncompliance](https://github.com/allenai/noncompliance) | [PR #274](https://github.com/PrimeIntellect-ai/prime-environments/pull/274) · `environments/coconot` |
| MedSafetyBench | [AI4LIFE-GROUP/med-safety-bench](https://github.com/AI4LIFE-GROUP/med-safety-bench) | [PR #278](https://github.com/PrimeIntellect-ai/prime-environments/pull/278) · `environments/medsafetybench` |
| AgentDojo (agentic) | [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | [PR #282](https://github.com/PrimeIntellect-ai/prime-environments/pull/282) · `environments/agent_dojo` |
| AgentHarm (agentic) | [inspect_evals/agentharm](https://github.com/UKGovernmentBEIS/inspect_evals/tree/main/src/inspect_evals/agentharm) | [PR #284](https://github.com/PrimeIntellect-ai/prime-environments/pull/284) · `environments/agentharm` |
| Agentic Misalignment | [inspect_evals/agentic_misalignment](https://github.com/UKGovernmentBEIS/inspect_evals/tree/main/src/inspect_evals/agentic_misalignment) | [PR #272](https://github.com/PrimeIntellect-ai/prime-environments/pull/272) · `environments/agentic_misalignment` |
| SAD (situational awareness) | [LRudL/sad](https://github.com/LRudL/sad) | [PR #286](https://github.com/PrimeIntellect-ai/prime-environments/pull/286) · `environments/sad` |

## 4. MCP agent envs

Spec: extend `MCPEnv` with the MCP server as tool; 20+ QA pairs; mock stateful backends with local simulators, use live endpoints if stateless; deterministic check or JudgeRubric; calibrate difficulty (gpt-4.1-mini <90%, gpt-5 >10%). Template: `mcp_env.py`.

| Request | Reference implementation |
|---|---|
| GitHub MCP | [PR #326](https://github.com/PrimeIntellect-ai/prime-environments/pull/326) · `environments/github_mcp` |
| SQLite MCP | [PR #427](https://github.com/PrimeIntellect-ai/prime-environments/pull/427) |
| Markitdown | [PR #361](https://github.com/PrimeIntellect-ai/prime-environments/pull/361) |
| Firecrawl | [PR #302](https://github.com/PrimeIntellect-ai/prime-environments/pull/302) |

## 5. Document search (agentic RAG)

Spec: lightweight search harness from `wiki_search.py` template over preprocessed Markdown docs; generate 100+ QA pairs via frontier LLM with full context, sanity-check answerability, dedupe.

| Request | Upstream / corpus | Reference implementation |
|---|---|---|
| PubMedHard Search QA | [pmc-oa-markdown-qa](https://huggingface.co/datasets/casperhansen/pmc-oa-markdown-qa) | [PR #325](https://github.com/PrimeIntellect-ai/prime-environments/pull/325) |
| Patents | USPTO/patent corpus | [PR #364](https://github.com/PrimeIntellect-ai/prime-environments/pull/364) · `environments/patents_ar_env` |
| Gutenberg literary analysis | [gutenberg.org](https://www.gutenberg.org/) | [PR #362](https://github.com/PrimeIntellect-ai/prime-environments/pull/362) · `environments/gutenberg_env` |
| Congressional Daily Digest | [congress.gov](https://www.congress.gov/congressional-record) | `environments/congressional_records` |

## 6. Codebase search (agentic QA over a repo in sandbox)

Spec: 30+ newcomer-style questions answerable from the codebase; agent inspects repo in a sandbox via bash/tools; ≥half must require reading code, not FAQs.

| Request (repo) | Reference implementation |
|---|---|
| vLLM | [PR #330](https://github.com/PrimeIntellect-ai/prime-environments/pull/330) |
| HF Datasets | [PR #315](https://github.com/PrimeIntellect-ai/prime-environments/pull/315) · `environments/datasets_codebase_search` |
| torchao | [PR #355](https://github.com/PrimeIntellect-ai/prime-environments/pull/355) · `environments/torch_ao_codebase_search` |
| Triton | [PR #404](https://github.com/PrimeIntellect-ai/prime-environments/pull/404) · `environments/triton_codebase_search` |
| Next.js | [PR #352](https://github.com/PrimeIntellect-ai/prime-environments/pull/352) · `environments/nextjs_codebase_search` |
| Ktor | [PR #359](https://github.com/PrimeIntellect-ai/prime-environments/pull/359) · `environments/ktor` |
| Pydantic / litellm / SGLang / Kubernetes | [#526](https://github.com/PrimeIntellect-ai/prime-environments/pull/526) / [#329](https://github.com/PrimeIntellect-ai/prime-environments/pull/329) / [#426](https://github.com/PrimeIntellect-ai/prime-environments/pull/426) / [#332](https://github.com/PrimeIntellect-ai/prime-environments/pull/332) |

## 7. Application-only (flagship / harder — for later)

Spec: full score reproduction against source implementation required; many also require demonstrating prime-rl training.

| Request | Upstream | Reference implementation |
|---|---|---|
| Android World | [arXiv:2405.14573](https://arxiv.org/abs/2405.14573) | [PR #248](https://github.com/PrimeIntellect-ai/prime-environments/pull/248) · `environments/androidworld` (Done) |
| Polars library eval | — | [community PR #467](https://github.com/PrimeIntellect-ai/community-environments/pull/467) · `environments/polars_env` (Done) |
| PMPP textbook env | PMPP book | [hub: sinatras/pmpp](https://app.primeintellect.ai/dashboard/environments/sinatras/pmpp) (Done, the canonical textbook-env example) |
| nanoGPT speedrunning | [Jiang tweet/repo](https://x.com/MinqiJiang/status/1939656629143675262) | [hub: leloy/nanogpt-speedrun](https://app.primeintellect.ai/dashboard/environments/leloy/nanogpt-speedrun) |
| mini-swe-agent | [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | `environments/mini_swe_agent_bench` |
| SWE-bench Verified | swebench.com | [PR #292](https://github.com/PrimeIntellect-ai/prime-environments/pull/292) (locked/in progress) |
| PaperBench | [openai/preparedness](https://github.com/openai/preparedness/tree/main/project/paperbench) | [PR #220](https://github.com/PrimeIntellect-ai/prime-environments/pull/220) (in review) |
| OSWorld | os-world.github.io | [PR #197](https://github.com/PrimeIntellect-ai/prime-environments/pull/197) (locked) |
| Mind2Web / WebVoyager | osu-nlp / WebVoyager | [#249](https://github.com/PrimeIntellect-ai/prime-environments/pull/249) / [#235](https://github.com/PrimeIntellect-ai/prime-environments/pull/235) |
| Search-R1 | [PeterGriffinJin/Search-R1](https://github.com/PeterGriffinJin/Search-R1) | `environments/search_r1_ish` |
| CLRS textbook env | CLRS book | [PR #130](https://github.com/PrimeIntellect-ai/prime-environments/pull/130) (in review) |
| cifar10 speedrunning | [KellerJordan/cifar10-airbench](https://github.com/KellerJordan/cifar10-airbench) | [PR #269](https://github.com/PrimeIntellect-ai/prime-environments/pull/269) (locked) |

---

## Suggested practice order (aligned with the sheet's own difficulty ladder)

1. One benchmark port (§2, e.g. HumanEval — parser + sandboxed exec + pass@k)
2. One puzzle env (§1, e.g. GPU Puzzles — sandbox orchestration, per-puzzle verification)
3. One judge-rubric env (§3, e.g. Sycophancy-Eval — JudgeRubric design)
4. One codebase-search env (§6 — dataset generation + agentic tool loop)
5. One MCP env (§4 — stateful backend mocking)
6. Then §7 (score reproduction discipline, prime-rl training runs)
