# Mock assessment 03 — build a PLATFORM (MCP env)

**Why this one is different.** Mock-01 and mock-02 were the same shape: implement logic behind a
CLI, graded by a deterministic reference. This mock changes the *type* to the skill you flagged —
**build a stateful platform the agent interacts with through tools**, then build a task + verifier
on top. That two-layer split (platform, then environments on top of it) is the interview→onsite shape
you half-remember from the arx call.

**Category:** §4 MCP agent envs from `pi-env-request-to-reference-map.md`. New framework on purpose:
Prime Intellect **verifiers** (`prime env init`, `vf-eval`), extending `MCPEnv` with the `mcp_env.py`
template — not Harbor. The concepts transfer; the point is to broaden the stack.

**Pick one (reference to diff against in parens):**
- **GitHub MCP** — build a *local stateful GitHub simulator* (repos/issues/PRs) + expose as MCP tools.
  Richest "build a platform" exercise. Reference: PR #326 · `environments/github_mcp`. **Recommended
  if you want the full platform-building rep.**
- **SQLite MCP** — lighter; the backend largely exists, you build the tool interface + tasks. Reference:
  PR #427. Pick this if time is tight.

## Time box
~2.5–3h (heavier than the CLI mocks). Say "go" + start time. I stay out; ping only if blocked. I grade
**and** we diff against the merged reference at the end — that diff is the real feedback.

## What to build (the two layers)

**Layer 1 — the platform.** A mock stateful backend + its tool interface:
- A local simulator holding state (e.g. an in-memory/SQLite GitHub-issues world: repos, issues, labels,
  comments, state transitions).
- MCP tools that are the agent's *only* way to act on it (create_issue, comment, close, search, …).
  Design the tool schemas — this is the platform-design skill the CLI mocks didn't test.

**Layer 2 — the environment on top.** Tasks + verifier:
- A set of tasks (start with ~6, the spec wants 20+ eventually), each a natural-language request the
  agent fulfills by calling tools.
- **Verifier: grade from backend state, not chat.** After the agent's tool calls, inspect the
  simulator's state to decide reward — a chat-only or lying agent must score 0. Deterministic checks
  where possible; `JudgeRubric` only for genuinely subjective bits. (This is the same
  "grade from a channel the agent can't forge" principle as your sidecar instinct — but now *you build
  the channel*.)

## Required, because they're the new skills here
1. **Tool-schema design** — clean, minimally-sufficient tools; note what you deliberately did/didn't expose.
2. **State-based grading** — the reward reads simulator state, not the transcript.
3. **Difficulty calibration** — `vf-eval` on 2 models (one weak, one strong); aim for the §4 band
   (weak <90%, strong >10%). Report the numbers.
4. **Design-decisions writeup (~1 page)** — backend-mock approach, tool surface, rubric choices, and the
   edge cases you handled.

## Self-check before done
- A correct tool sequence (your oracle) solves each task; a do-nothing / chat-only agent scores ~0.
- At least one task where the naive-but-wrong tool sequence is graded partial (proves state-based, graded reward).
- Note any place your grader could be satisfied without the backend actually reaching the goal state.

## Grading
I review against the ARX axes (realism, verifier correctness, fairness, un-gameability, failure-mode depth),
then we pull the merged reference PR and diff your choices — backend mocking, tool schema, rubric/parser,
sandbox use, difficulty calibration, edge cases. Where you diverge, we figure out who's right.

(Next untried axis after this: §3 judge-rubric envs — LLM-as-judge grading, which none of your mocks have used.)
