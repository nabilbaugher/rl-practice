# Mock assessment 01 — ARX-style

**Format:** build an RL environment representing a stateful real-world system, create a
complete task within it (instruction + verifier), and write an analysis of why models pass
or fail. Harbor framework. You scope it — triage is part of what's scored.

**Time box:** real is ~4h. Pick one:
- Full (~4h): everything below, polished.
- Core (~2.5h, recommended today): environment + one task + a fair/un-gameable verifier +
  a one-page failure-mode analysis. Skip multi-step and extras.

Start the clock when you say go. I won't help build — ping me only if genuinely blocked.
I grade at the end.

---

## Domain (assigned): Inventory & order fulfillment

Model a small warehouse/fulfillment service the agent operates. Core state: products with
stock levels, customer orders, and reservations. The agent implements the operations; your
environment + verifier judge whether it did so correctly and without gaming.

Minimum interesting behaviors the system should support (you decide the exact API/contract):

- Place an order against available stock; reject or backorder when insufficient.
- Reserve/commit stock atomically — no overselling under any sequence.
- Idempotent order submission (a repeated order id must not double-decrement).
- Cancellations/returns that restore stock.

This is deliberately the "real" version of the ledger: more entities, more invariants, more
ways to be subtly wrong.

## What to build

1. **Environment** — a Harbor task dir. Decide single-container vs a backing store (a DB
   sidecar is the realistic choice and lets your verifier read state the agent can't forge —
   but only if it fits your time box; a clean single-container design done well beats a broken
   sidecar). Starter code with the operation(s) left unimplemented.
2. **Task** — `instruction.md` that pins down the contract tightly enough that "correct" is
   single-valued (remember the ambiguity audit: spec the load-bearing decisions, eliminate or
   relax the incidental ones).
3. **Verifier** — fair (passes every defensible correct implementation) and hard to game
   (a do-nothing or hardcoded solution scores 0). Use invariants + randomized sequences +
   an independent reference, and grade from a channel the agent can't tamper with.
4. **Oracle solution** — `solution/solve.sh` so the task is sanity-checkable.
5. **Failure-mode analysis** — 1 page: what a model would get wrong, what gaming attempts your
   verifier defeats and how, and any fairness risks you consciously accepted.

## You will be graded on (ARX's actual axes)

- **Environment realism** — does it model a real stateful system, no slop.
- **Verifier correctness** — does it actually detect right vs wrong.
- **Fairness** — does it pass defensible-but-different correct solutions.
- **Un-gameability** — can a lazy/adversarial agent get reward without doing the work.
- **Depth of failure modes surfaced** — the analysis.

## Self-check before you call it done
- Run your verifier against the oracle (should pass) and against a do-nothing stub (should fail).
- Run it against at least one *defensible alternative* implementation — if it fails that, you
  have a fairness bug (this is the divergence check from the ledger).
