# Cross-validation: local Z3 vs reasoning.services (2026-11-27)

A one-shot audit of the plugin's `local` Z3 oracle against the live reasoning.services
`Formal_Logic` managed connector (the `remote` lane), over the whole formal-logic benchmark:
44 discriminating propositional items + 7 Trace-Ledger oracle-validation rows = **51 problems**
(46 `entails`, 5 `fol_prove`). Every call was issued to the real connector this session; verdicts
were recorded through the deterministic harness + ledger.

## Headline

| metric | value |
| --- | --- |
| agreement (remote vs local oracle, over answered) | **0.960** (48/50), 95% CI 0.865–0.989 |
| coverage (remote produced a verdict) | **0.980** (50/51) |
| correct over all eligible | 0.941 (48/51) |
| **genuine logical disagreements** | **0** |

On every one of the 46 genuine entailment / non-entailment questions where both engines return a
verdict, **they agree**. The three non-agreements below are not logic errors in either engine.

## The three divergences (all explained)

| # | problem | local | remote | what it is |
| --- | --- | --- | --- | --- |
| 1 | `pigeonhole_3_2` | `inconsistent_premises` | `entails` | Inconsistent premises classically entail everything (remote, correct). Our local lane instead **flags the vacuity** — the exact "'Consistent' can be vacuous" footgun the Trace Ledger documents. Local is deliberately stricter. |
| 2 | `pigeonhole_2_1` | `inconsistent_premises` | `entails` | Same as above. |
| 3 | `peirce_tautology` | `entails` | `error` (refused) | The conclusion `((a -> b) -> a) -> a` is a tautology with **no premises**; the reasoning.services connector **rejects an empty premise list**. Our local lane proves it. An input-validation limitation of the remote, not a logic error. |

## Reading

- **The local oracle is validated.** Across 48 cases with a shared definite answer, local Z3 matches
  reasoning.services exactly — so the "Measured" propositional verdicts the toolkit leans on are
  trustworthy against an independent implementation.
- **The toolkit surfaced the edge cases as checkable facts**, not noise: two are a definitional
  choice (local flags inconsistent premises; remote reports classical vacuous entailment), one is a
  remote input limit. The harness *measured* the disagreement; which engine is "right" on each is
  *asserted* judgment — the Measured/Asserted line held under real divergence.
- The subagent (LLM) lane is not in this run — it needs the plugin enabled so its tool-locked critic
  is dispatchable. With it, the same 51-problem sweep becomes a true three-way comparison.

Verdicts are a point-in-time capture from the trial connector; re-run `scripts/seed_examples.py`
gold stays fixed, and the remote column is reproducible against a live connector.
