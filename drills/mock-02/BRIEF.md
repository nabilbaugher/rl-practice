# Mock assessment 02 — ARX/Mechanize-style

Same format as mock-01: build an RL environment for a stateful real-world system, a complete
task within it (instruction + verifier), an oracle, and a failure-mode analysis. Harbor. You scope it.

**Time box:** ~2.5h core (recommended). Say "go" + note your start time. I stay out of it and grade
at the end; ping me only if blocked on Harbor mechanics.

**Why this domain:** last mock your one real ding was a *state-transition precedence* fairness gap
(does a rejected op consume the id?). This domain is chosen to be full of that exact class of decision.
Two requirements are promoted to first-class this time (both things you skipped in mock-01):
1. **Graded reward** — emit `reward.json` with partial credit (e.g. fraction of suites passed), not just 1/0.
2. **A failure-path ambiguity audit** — see deliverable 5.

---

## Domain (assigned): a workflow / job scheduler with dependencies

Model a small DAG-based job scheduler (think a tiny Airflow/Temporal core). The agent implements the
operations; your environment + verifier judge correctness and un-gameability. Persist state however you
like (SQLite sidecar is the realistic choice; single-container is fine if done well).

**Entities.** Jobs, each with: `job_id`, `status`, `deps` (list of job_ids it depends on), `max_retries`,
`attempts`. Statuses live in a lifecycle you define (e.g. PENDING / RUNNING / SUCCEEDED / FAILED / CANCELLED).

**Operations (agent implements — you decide exact contract):**
- `submit_job(job_id, deps, max_retries)`
- `start_job(job_id)` — may only run when its dependencies are satisfied
- `complete_job(job_id, success)` — success → done; failure → retry or terminal-fail
- `cancel_job(job_id)`

**Invariants to consider (not exhaustive — find more):**
- No job is RUNNING unless all its deps are SUCCEEDED.
- No dependency cycles.
- `attempts` never exceeds `max_retries + 1`.
- Terminal states are stable except via transitions you explicitly define.

## The decision points you MUST pin (this is the whole point)

For each, `instruction.md` must give a single answer, and your verifier must enforce exactly that —
no more (fairness), no less (un-gameability). These are all "what happens to state and to *dependents*
on the failure/terminal path":

- Submit referencing a dep that doesn't exist yet (forward reference): allow or reject?
- Submit that would create a cycle: rejected — detected when?
- `start_job` when a dependency FAILED or was CANCELLED: reject? does the job become permanently unstartable?
- `complete_job(success=False)` with retries remaining: exactly what state, and can it re-run? attempts semantics.
- Permanent failure of a job: do its dependents auto-cancel, auto-fail, or block forever?
- `cancel_job` on a RUNNING job vs a SUCCEEDED job vs a job with dependents: what cascades?
- Re-submitting an existing `job_id`, and reusing an id whose prior op *rejected* (your mock-01 miss).

## Deliverables

1. **Environment** — Harbor task dir with starter code (operations unimplemented).
2. **Task** — `instruction.md` pinning every decision point above; relax the genuinely incidental ones.
3. **Verifier** — fair + hard to game: independent reference, invariants, targeted + randomized sequences,
   graded `reward.json`, graded from a channel the agent can't forge.
4. **Oracle** — `solution/solve.sh` for sanity-checking.
5. **Failure-path ambiguity audit** (~1 page) — a table with a row per operation answering: *on reject, on
   failure, and on a terminal-state input, what happens to (a) this job's state and (b) its dependents?*
   Plus: which gaming attempts your verifier defeats, and any fairness risks you consciously accepted.

## Graded on (ARX axes)
Environment realism · verifier correctness · fairness · un-gameability · depth of failure modes.

## Self-check before done
- Oracle passes; do-nothing stub scores ~0; a graded partial impl scores in between (proves the reward is graded).
- Run against ≥2 **defensible alternatives** that differ on the precedence decisions — if a defensible one
  fails, that's the fairness bug. Write the divergence check like the one that caught you last time.
