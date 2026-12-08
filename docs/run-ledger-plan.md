# Plan: run ledger and cost-per-success routing for autocrank

Status: proposal · 2026-12-08

## Goal

Learn from data which model and effort setting to use for each autocrank task type
(referee, falsify, develop, decompile, manuscript verify), instead of fixing that choice in
the harness by hand.

The metric is **cost per successful task**: tokens (or dollars) divided by outcomes that held up,
not by attempts. The harness still carries out the policy; the ledger is what tells us whether
the policy is right.

Names for the pattern: telemetry-driven model routing, chosen on a cost/quality Pareto frontier.
Later it can run as a contextual bandit, with a small exploration share.

## Why the harness alone isn't enough

- Referee receipts in `.evidence/<thread>/<card>.json` record `reviewer: "driver:claude-code"`.
  They don't record the model, effort level, tokens, cost or wall time. Nothing in the repo can
  answer "what did that verdict cost?" today.
- If we only dictate the policy ("referee = Opus, high effort"), we never find out whether a
  cheaper setting would give the same verdicts, or whether the expensive one is missing gaps.
- Token spend is being measured by hand right now. That doesn't scale, and the numbers are
  disconnected from outcomes.

## Design

### 1. Ledger location and format

- Write one file per run to `.ledger/runs/<utc-timestamp>-<short-uuid>.json`. Using one file per
  run avoids merge conflicts under `autocrank sync`, which an append-only JSONL file would hit.
- Keep it **outside `.evidence/`**. Hard rule 1 says agents never write there, and the ledger is
  operational telemetry, not epistemic state.
- Commit it to git, so the history is shared and stays around over time. It's small.

### 2. Row schema (v1)

```json
{
  "schema": 1,
  "run_id": "2026-12-08T06-26-01Z-a1b2c3",
  "task_type": "referee",              // referee | falsify | develop | decompile | manuscript_verify | orient
  "thread": "kott",
  "card": "local-global-restriction",
  "claim_hash": "b1bace…",             // joins to the .evidence receipt
  "driver": "claude-code",
  "model": "claude-opus-5-5",
  "effort": "high",
  "invocation": "autocrank referee run", // or "subagent", "cook", "manual"
  "tokens": { "input": 0, "output": 0, "cache_read": 0, "cache_write": 0 },
  "cost_usd": 0.0,
  "wall_ms": 0,
  "raw_outcome": "GAP",                // what the run produced (verdict, check pass/fail, …)
  "card_features": {                   // for difficulty normalization
    "proof_chars": 0, "n_deps": 0, "dep_depth": 0, "n_checks": 0, "has_lean": false
  },
  "git_sha": "7b99dcf",
  "autocrank_version": "x.y.z"
}
```

### 3. Success labels (the hard part)

A referee run "succeeding" doesn't mean it returned a verdict. Success is decided **later**, by
a separate labeler that writes `.ledger/labels/<run_id>.json` and never edits run rows:

| Label | Meaning for a referee run |
|---|---|
| `confirmed` | A later independent referee on the **same `claim_hash`** gave the same verdict, or human sign-off (`autocrank verify`) agreed with it |
| `overturned` | A later independent referee or a human disagreed, or a PASS card was later found wrong |
| `gaps_real` | A GAP verdict whose listed gaps led to a proof edit (new `claim_hash`) that then passed |
| `pending` | No independent signal yet |

For checks (`falsify`/`sanity`/`formal_proof`), success is mechanical: the receipt says
`passed: true`, and Lean axioms are clean.

A labeler that cites Lean or Python check results is more trustworthy than one that only
compares LLM verdicts. Keep track of which source produced each label.

### 4. Capture

Start with whichever route is least work, in this order:

1. **The driver wrapper (preferred).** `autocrank referee run` and `autocrank cook` already spawn
   the driver as a fresh process. If the `claude-code` driver calls `claude -p --output-format json`,
   the result includes usage and cost per model. Have autocrank write the ledger row right after
   it records the receipt. This needs a small upstream change to autocrank.
2. **A Claude Code `SubagentStop` / `Stop` hook** for referees run as subagents in an interactive
   session. The hook payload gives the transcript path, so we can sum `usage` from the transcript
   and append a row. It can live in `.claude/settings.json` next to the existing autocrank hooks.
3. **OpenTelemetry export** (`CLAUDE_CODE_ENABLE_TELEMETRY=1`) as a fallback or cross-check. It
   gives token and cost metrics broken down by model, but has to be joined to tasks by timestamp
   or session, which makes it less precise.

Before relying on any of these, check the exact field names in the current Claude Code docs.

### 5. Reporting

Write a script, `scripts/ledger_report.py` (or `autocrank ledger report` upstream). For each
`task_type × model × effort` it prints:

- n runs, n labeled, success rate (with a Wilson interval, since samples are small)
- median and p90 tokens and cost per run
- **cost per success** = total cost / number of `confirmed` + `gaps_real` labels
- the Pareto frontier: drop any setting that another setting beats on both cost and success rate

Also, broken out by `card_features` bucket, so that "cheap" doesn't just mean "got the easy cards".

### 6. Routing policy (later)

- Put the policy in a checked-in file, e.g. `routing.toml`: `task_type → (model, effort)`, plus
  an optional escalation (for example, run a cheap referee first and escalate on PASS, because a
  wrong PASS costs the most).
- Regenerate it from the report by a rule we can review, not automatically at first. A human
  approves each change.
- Exploration: send about 10–20% of runs to a non-default setting so the data stays current when
  models or prompts change.

## Phases

| Phase | Deliverable | Done when |
|---|---|---|
| 0. Backfill | Turn the existing manual token measurements into ledger rows | Past referee runs appear with `invocation: "manual"` |
| 1. Capture | Hook-based (or driver-based) automatic row writing for referee runs | Every new `referee run` produces a row with no manual step |
| 2. Calibration set | About 10 cards with known ground truth (some PASS, some with known real gaps, at least one seeded flaw). Run each candidate setting 2–3× | We have a first success-rate estimate per setting |
| 3. Labeler | A script that derives labels from later receipts, `verify` sign-offs and check results | Labels update on `autocrank sync` or on demand |
| 4. Report | Cost per success and a frontier table per task type | The owner can read one table and pick a policy |
| 5. Routing | `routing.toml` read by the harness, with exploration | Defaults come from data, and changes are reviewed |
| 6. Extend | The same ledger for falsify, develop and decompile | All `cook` steps are logged |

Phases 0–2 are worth doing even if nothing after them ships: they replace hand measurement and
give the owner real numbers.

## Risks and guardrails

- **Goodhart.** If success means "agrees with the previous referee", models that rubber-stamp
  will look good. Weight labels from checks and humans above LLM-vs-LLM agreement, and keep
  seeded-flaw cards in the calibration set so they keep measuring this.
- **Wrong PASS costs far more than a wasted GAP.** Weight overturned PASS verdicts heavily
  (cost-sensitive scoring), or route PASS candidates to a stronger second referee.
- **Small samples.** With dozens of runs per setting, report intervals, not point estimates, and
  don't switch policy on noise.
- **Prompt drift.** A change to the referee prompt or skill invalidates older comparisons.
  Record a prompt/skill hash in each row (add `prompt_hash` in v2).
- **Blindness rule.** The ledger must never be fed into referee prompts. Referees stay
  zero-history (hard rule 3).
- **Privacy.** The ledger holds tokens, models and hashes. Leave proof text and verdict notes in
  `.evidence/`.

## Open questions for the owner

1. Should the ledger go upstream into autocrank (`autocrank ledger …`), or stay as a repo-local
   hook and script in sempliner first?
2. Should cost be measured in dollars (API pricing) or subscription tokens? Is anyone running
   referees on a subscription plan where dollars aren't the real constraint?
3. Who can approve a routing change, and how often should it be reviewed?
4. Which cards can serve as the ground-truth calibration set, and are we willing to plant one or
   two deliberately broken proofs?
