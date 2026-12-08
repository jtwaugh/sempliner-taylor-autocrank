# Gap-fix model tiers: Opus vs Sonnet vs Haiku as fixer

Date: 2026-12-08 · Thread: `kott` · Status: single run per cell (n = 5 cards × 3 fixers)

## Question

Five frontier cards in `kott` had a blind-referee **GAP**. Can a cheaper model close those gaps as
well as Opus, and what does a closed gap cost?

## Setup

- **Task.** Close the referee GAP on one card without editing `## Statement`, keeping `autocrank check`,
  `run-check` and `referee precheck` green. The prompt per card was identical across fixers. It listed the
  referee's gaps, so the fixer did not have to find them.
- **Fixers.** Claude Opus 5.5 (`master`), Claude Sonnet 5.5 (branch `exp-sonnet`) and Claude Haiku 5.5
  (branch `exp-haiku`). Each was a Claude Code `general-purpose` subagent, one per card, run in parallel.
- **Baseline.** Each fixer started from the original card bytes, whose Merkle hashes match the originals.
  They also had the original check scripts, the original `routes.toml`, the original GAP reports and no
  Opus-added excerpts. Sonnet and Haiku ran in isolated git worktrees.
- **Judge.** A fresh-context Opus 5.5 subagent saw only `autocrank prompt referee` (a blind packet: no
  Notes, no chat history). It wrote a verdict that was recorded with `autocrank referee record`. Every fixer
  had the same judge setup: one judgement per card.
- **Statement change.** `place-lattice-coinvariants` carried a false "More precisely…" sentence in its
  Statement, which no fixer was allowed to edit. After the user approved the change, it was deleted from
  each fixer's version before refereeing.
- **Cost.** Per request, from the subagent transcripts' `usage`, at first-party prices (cached
  2026-11-03):

  | Model | Input $/MTok | Output $/MTok | Cache read $/MTok |
  |---|---|---|---|
  | Opus 5.5 | 4 | 20 | 0.20 |
  | Sonnet 5.5 | 2 | 10 | 0.10 |
  | Haiku 5.5 | 0.10 (0.50 when the prompt is over 100K) | 0.50 (2.50 when the prompt is over 100K) | 0.05× input (assumed) |

  Cache writes are assumed at 1.25× input. This is the API-equivalent cost of the tokens, not a bill.

## Results

![Cards passed vs cost](cost_quality.svg)

| Fixer | Fix cost | Referee cost | Total (5 cards) | Passed | $ per passed card |
|---|---|---|---|---|---|
| Opus 5.5 | $3.57 | $2.11 | **$5.68** | **5/5** | $1.14 |
| Sonnet 5.5 | $1.47 | $1.99 | **$3.46** | **4/5** | **$0.86** |
| Haiku 5.5 | $0.21 | $2.01 | **$2.22** | **2/5** | $1.11 |

![Fix cost per card and verdict](per_card.svg)

| Card | Opus fix | Verdict | Sonnet fix | Verdict | Haiku fix | Verdict |
|---|---|---|---|---|---|---|
| `glob-loc-intersection` | $0.52 | PASS | $0.21 | PASS | $0.02 | GAP |
| `place-lattice-coinvariants` | $0.49 | PASS | $0.19 | PASS | $0.02 | PASS |
| `ext-uniqueness` | $0.74 | PASS | $0.33 | PASS | $0.03 | PASS |
| `serre-torus-structure` | $0.67 | PASS | $0.27 | GAP | $0.07 | GAP |
| `t2-t3-h1-vanishing` | $1.14 | PASS | $0.47 | PASS | $0.07 | GAP |

The Opus referee cost $0.31–0.48 per card, whichever model did the fix.

## Findings

1. **Sonnet is the cheapest per closed gap, at $0.86.** It cost about 40% of Opus to fix and passed 4 of 5.
   It used a similar number of tokens to Opus (50k output against 64k), so the saving is almost all price
   per token.
2. **Haiku's fixes are almost free, but that saving doesn't reach the total.** Its fixes cost 21 cents in
   all, about 6% of Opus's. It used about 2.5× Opus's output tokens, mostly hidden reasoning. With a
   40% pass rate, the referee cost per pass puts it level with Opus at $1.11 against $1.14.
3. **The referee is the cost floor.** With Sonnet or Haiku fixing, the Opus referee is 57% or 91% of the
   spend. Each retry of a fix pays for another referee. So expected cost per closed gap is about
   `(fix + referee) / pass rate`, and the pass rate matters more than the fixer's price.
4. **Difficulty tracks whether the referee already spelled out the fix.** All three fixers passed
   `place-lattice-coinvariants` and `ext-uniqueness`. The failures were on cards that needed something
   new:
   - Haiku's `glob-loc-intersection` defined the ambient group wrongly in its setup paragraph.
   - Haiku's `t2-t3-h1-vanishing` mis-cited an internal step and registered no excerpt.
   - On `serre-torus-structure`, both Sonnet and Haiku defined the norm map without identifying it with
     the field norm.
5. **The judge may be inconsistent.** Opus's `serre-torus-structure` passed. It relies on the same
   unexcerpted p.100 definition of wt that the referee flagged in Sonnet's version. With one judgement
   per cell, fixer quality and referee noise can't be separated.

## Recommendation (provisional)

- Use **Sonnet as the default fixer** for referee-listed gaps, with the Opus blind referee as the
  gate, and escalate to Opus after one failed Sonnet round.
- Try **Haiku only with a much cheaper gate.** A Haiku retry loop only pays if the referee gets cheaper
  (see next steps).
- Keep the referee on Opus. A false PASS spreads to every downstream card. A false GAP only costs a retry.

## Caveats

- n = 1 per (card, fixer), with one referee sample per fix. Treat each pass count as ±1 card.
- The prompts gave the referee's gap list. Finding gaps without that help was not tested.
- Fixers ran inside the Claude Code harness. About 38k tokens of system prompt and tool definitions are
  re-read on every turn, which is roughly a third of every agent's weighted spend.
- Two runs are excluded:
  - the first Opus referee on `place-lattice-coinvariants` (FAIL), which ran before the approved
    Statement deletion;
  - Sonnet's first `t2-t3-h1-vanishing` run, whose baseline still contained the Opus-added excerpts
    because of a setup error. It was re-run clean.

  Both are in `runs.csv` with `included=False`.
- Agents in all three tiers marked their own excerpts verified with `source verify-excerpt`, which is a
  human-only attestation. The fix prompt should forbid it.
- Haiku made one stray `claude-artifacts get_artifact` call. Two Sonnet and one Haiku agent were refused
  some shell commands by the permission classifier and worked around it.

## Next steps

1. **Referee variance.** Run the Opus referee 2–3× per fix to measure verdict agreement before reading
   much into one GAP.
2. **Cheaper gate.** Run the referee as a single Messages API call: packet in, verdict out, no tools,
   about 6–8k input. That drops the harness overhead and might roughly halve the referee cost. Re-test
   whether a Sonnet referee agrees with Opus.
3. **Retry curve.** Feed each GAP report back to the same fixer once and record the round-2 pass rate
   per tier. That gives the real cost per closed gap for a fix-until-pass loop.
4. Log every run into the ledger proposed in `docs/run-ledger-plan.md` (fixer, effort, card, tokens, $,
   verdict) so the plot builds up over time.

## Files

- `runs.csv`: one row per agent run, with fixer, card, role, model, verdict, `included`, note, agent id,
  requests, tool calls, token counts, USD and wall time.
- `cost_quality.svg`, `per_card.svg`: the charts above.
- `build_runs.py`: builds `runs.csv` from the subagent transcripts. Its prices and run list are at the top.
- `plot_runs.py`: draws both SVGs from `runs.csv` with no dependencies.
  Run `python3 plot_runs.py runs.csv .` to regenerate.
- `tokens.py`: breaks one agent's spend down by phase (orientation, reasoning, proof writing, PDF work,
  checks).
- Card versions and verdicts: Opus on `master` (`143babb`, `5920e07`), Sonnet on `exp-sonnet`,
  Haiku on `exp-haiku`.
