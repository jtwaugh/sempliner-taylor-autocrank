# Cost-Quality frontier for gap fixes on kott

Status: experiment report and logging proposal (v2) · 2026-12-08 ·
Published page: <https://claude.ai/artifact/Jkx4tSJ7FhF8Ln7MFwrPSY> (source: `docs/run-ledger-plan.html`)

We gave the same five flawed proofs to three Claude models, Opus 5.5, Sonnet 5.5 and Haiku 5.5, and asked
each to repair them. A separate Opus agent then judged every repair, and we recorded what each attempt cost.
The proofs come from *kott*, our working copy of a paper on Kottwitz cohomology. Each proof had a *gap*, a
missing or unjustified step that an earlier reviewer had found. A repair *passes* when the judging agent
accepts the proof. That agent works *blind*: it sees only the proof and its checks, with no chat history and
no record of which model wrote it.

Sonnet repaired gaps most cheaply, at **$0.86 per passed repair**, against $1.14 for Opus and $1.11 for Haiku.
Most of the money went to the judging, not the repairing: the Opus judge took 57–91% of the spend when
Sonnet or Haiku did the repair. This document then sets out how to log every run's cost and quality
automatically, so that estimates like these build up over time and users can choose to share them.

![Cards passed vs cost](experiments/2026-12-08-gap-fix-model-tiers/cost_quality.svg)

The hollow dot is the repair cost only, and the filled dot is the repair plus judging. The cost-quality
frontier is the set of models that no other model beats on both cost and pass rate. Each model tried each
proof once, so treat every pass count as ±1.

## Background: the tool, its pieces and its rules

**autocrank** is a command-line tool that runs on the user's own machine. It breaks mathematical papers into
small claims and has AI agents check and prove them. Nothing it does goes to a server. **sempliner** is our
autocrank workspace for two preprints by J. Sempliner and R. Taylor. Its repo is public:
[jtwaugh/sempliner-taylor-autocrank](https://github.com/jtwaugh/sempliner-taylor-autocrank). These are the
terms the rest of the document uses.

| Term | Meaning |
|---|---|
| Thread | The cards for one paper. `kott` is the thread for *Cocycles for Kottwitz Cohomology* ([its cards](https://github.com/jtwaugh/sempliner-taylor-autocrank/tree/master/threads/kott/cards)). |
| Card | A Markdown file holding one claim: a `## Statement`, a `## Proof`, links to the cards it depends on, and bound check scripts in Python or Lean. The Statement can be locked, and then only the owner can approve a change to it. |
| Excerpt | A verbatim quote from the source PDF that a proof cites. Marking an excerpt verified (`source verify-excerpt`) says a person checked it against the page. |
| Claim hash | A hash of a card's Statement, Proof and checks, together with the hashes of its dependencies. Any edit gives the card a new hash, so a verdict is tied to the exact text it judged. |
| Checks | `autocrank check` validates the card files and the links between them. `run-check` runs a card's scripts, and `referee precheck` catches mechanical problems before a referee is called. A card that passes all three is "green". |
| Referee and verdicts | An agent that audits one card's proof and returns **PASS** (the proof is complete), **GAP** (a step is missing or unjustified, listed in a *gap report*) or **FAIL** (the proof or the statement is wrong). A *blind* referee runs in a fresh context and sees only the packet that `autocrank prompt referee` builds: the card, its dependencies' statements, its check sources and its excerpts. |
| Fixer | An agent that edits a card's proof to close the gaps in a gap report. A *gap fix* is one fixer attempt on one card. |
| Receipts | JSON files in `.evidence/` that autocrank writes when it records a check result or verdict. Agents never edit them by hand. |
| Harness | The program that runs an agent and supplies its system prompt and tools. Here that is Claude Code, either as a *subagent* inside a session or through its non-interactive `claude -p` mode. |
| Workbench | autocrank's local web interface (`autocrank serve`), where the owner reads cards and verdicts. |
| Owner | The person running the workspace. Only the owner approves Statement changes and, later, routing changes. |
| Run | One agent invocation: a single fixer or referee attempt on a single card. The whole comparison is called *the experiment*. |

Of autocrank's hard rules, three matter here. Agents never edit `.evidence/`. A card is never refereed in the
same session that edited it, so referees always start with no history. A locked Statement is never changed
without the owner's approval.

## The experiment: a cheaper fixer works if a strong referee gates it

- **Task.** Five cards in `kott` had a GAP verdict from a blind referee. Each fixer had to close the gaps
  without editing the card's Statement and keep the card green. The prompt for each card was the same for
  every fixer and included the gap report, so fixers didn't have to find the gaps themselves.
- **Fixers.** Opus, Sonnet and Haiku 5.5, working on the git branches `master`, `exp-sonnet` and
  `exp-haiku`. Each was a Claude Code subagent, one per card, run in parallel. All three started from the
  same card files, check scripts and gap reports. Sonnet and Haiku worked in separate checkouts so they
  couldn't see each other's edits.
- **Judge.** One blind Opus 5.5 referee per repaired card, recorded with `autocrank referee record`. That
  makes 15 fixes and 15 referee verdicts.
- **Cost.** Each subagent transcript logs token counts per API request. We priced them at Anthropic's
  first-party API rates as of 3 November 2026. Writing to the prompt cache was billed at 1.25× the input
  rate, and reading from it at a small fraction. These are API-equivalent costs, not a bill. A script,
  `build_runs.py`, turned the transcripts into `runs.csv`, a table with one row per run.

| Fixer | Fix | Referee | Total | Passed | $ / pass |
|---|---:|---:|---:|---:|---:|
| Opus | $3.57 | $2.11 | $5.68 | 5/5 | $1.14 |
| Sonnet | $1.47 | $1.99 | $3.46 | 4/5 | **$0.86** |
| Haiku | $0.21 | $2.01 | $2.22 | 2/5 | $1.11 |

The referee's share of the total was 37% with Opus fixing, 57% with Sonnet and 91% with Haiku.

### Per card

The five cards, by their ids in the `kott` thread. Each verdict links to that fixer's version of the card on
its branch.

| Card | Opus fix | Verdict | Sonnet fix | Verdict | Haiku fix | Verdict |
|---|---:|---|---:|---|---:|---|
| `glob-loc-intersection` | $0.52 | [PASS][o1] | $0.21 | [PASS][s1] | $0.02 | [GAP][h1] |
| `place-lattice-coinvariants` | $0.49 | [PASS][o2] | $0.19 | [PASS][s2] | $0.02 | [PASS][h2] |
| `ext-uniqueness` | $0.74 | [PASS][o3] | $0.33 | [PASS][s3] | $0.03 | [PASS][h3] |
| `serre-torus-structure` | $0.67 | [PASS][o4] | $0.27 | [GAP][s4] | $0.07 | [GAP][h4] |
| `t2-t3-h1-vanishing` | $1.14 | [PASS][o5] | $0.47 | [PASS][s5] | $0.07 | [GAP][h5] |

[o1]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/master/threads/kott/cards/glob-loc-intersection.md
[o2]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/master/threads/kott/cards/place-lattice-coinvariants.md
[o3]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/master/threads/kott/cards/ext-uniqueness.md
[o4]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/master/threads/kott/cards/serre-torus-structure.md
[o5]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/master/threads/kott/cards/t2-t3-h1-vanishing.md
[s1]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-sonnet/threads/kott/cards/glob-loc-intersection.md
[s2]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-sonnet/threads/kott/cards/place-lattice-coinvariants.md
[s3]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-sonnet/threads/kott/cards/ext-uniqueness.md
[s4]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-sonnet/threads/kott/cards/serre-torus-structure.md
[s5]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-sonnet/threads/kott/cards/t2-t3-h1-vanishing.md
[h1]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-haiku/threads/kott/cards/glob-loc-intersection.md
[h2]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-haiku/threads/kott/cards/place-lattice-coinvariants.md
[h3]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-haiku/threads/kott/cards/ext-uniqueness.md
[h4]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-haiku/threads/kott/cards/serre-torus-structure.md
[h5]: https://github.com/jtwaugh/sempliner-taylor-autocrank/blob/exp-haiku/threads/kott/cards/t2-t3-h1-vanishing.md

The Opus referee cost $0.31–0.48 per card, whichever model did the fix.

### Findings

1. **Sonnet is cheapest per passed repair.** It used about as many tokens as Opus (50k output tokens against
   64k), so nearly all of the saving comes from the lower price per token.
2. **Haiku's saving doesn't reach the total.** Its fixes cost about 6% of Opus's, even though it wrote about
   2.5× as many output tokens, mostly hidden reasoning. At a 40% pass rate, the referee cost per pass
   cancels that saving.
3. **The referee sets the minimum cost.** This experiment had no retries, but in practice a failed fix gets
   another attempt, and every attempt needs a new referee. So the expected cost per closed gap is about
   `(fix + referee) / pass rate`, and the pass rate matters more than the fixer's price.
4. **Difficulty depends on whether the gap report already spelled out the fix.** All three fixers passed
   `place-lattice-coinvariants` and `ext-uniqueness`. The failures were on cards that needed something new:
   Haiku defined the ambient group wrongly in `glob-loc-intersection`, and on `serre-torus-structure` both
   Sonnet and Haiku defined the norm map without identifying it with the field norm.
5. **The referee may be inconsistent.** Opus's `serre-torus-structure` passed, yet it relied on a definition
   from p. 100 of the paper with no excerpt behind it, which is the very thing the referee flagged in
   Sonnet's version. With one verdict for each card and fixer, we can't tell fixer quality apart from referee
   noise.

> **Worked estimate for an escalation policy.** Suppose Sonnet fixes first, and a card goes to Opus if
> Sonnet's fix gets a GAP. Then the cost is about 0.69 + 0.2 × 1.14 ≈ **$0.92 per gap**, with every gap
> closed, against $1.14 for Opus alone. The inputs are per-card averages from this experiment: Sonnet fix
> plus referee $0.69, Opus $1.14, Sonnet pass rate 0.8. We assume Opus passes every card it gets.

**Excluded runs.** Two runs are kept in `runs.csv` with `included=False`. First, the Statement of
`place-lattice-coinvariants` contained a false sentence that no fixer was allowed to touch. The owner
approved deleting it, and the one Opus referee run made before the deletion is excluded. Second, one Sonnet
fix started from files that already held Opus's new excerpts, because of a setup error. It was rerun
cleanly.

**Rule breaks.** Agents in all three tiers marked their own excerpts verified, which is a person's job. One
Haiku agent made a stray call to an unrelated tool. Two Sonnet agents and one Haiku agent had shell commands
refused by Claude Code's permission check and found other ways to do the work. Data and scripts are in
[`docs/experiments/2026-12-08-gap-fix-model-tiers/`](experiments/2026-12-08-gap-fix-model-tiers/).

## The original proposal: a ledger of runs, judged by outcomes that hold up

Before the experiment, this file (v1, in commit `143babb`) proposed learning which model and effort setting
to use for each autocrank task from data, instead of fixing the choice by hand. The tasks are refereeing;
falsifying (trying to break a claim on small cases); developing a proof; decompiling a paper into cards; and
verifying a manuscript. Its measure was **cost per success**: total spend divided by outcomes that held up,
not by attempts.

### Why it was needed

Referee receipts record only `reviewer: "driver:claude-code"`, with no model, effort level, tokens, cost or
time. So nothing in the repo could say what a verdict cost, or whether a cheaper setting would have given the
same verdicts. Token spend was being measured by hand, separately from outcomes.

### The ledger

- One JSON file per run in `.ledger/runs/`. With one file per run, two machines can't create merge conflicts
  by appending to the same log.
- Kept outside `.evidence/`, because it is operational data, not evidence about the math. Committed to git
  so the history is shared.
- Each row records task type, thread, card, claim hash, driver, model, effort, how the run was started,
  token counts, `cost_usd`, wall time, the raw outcome (the verdict or check result as produced), a few card
  features for difficulty, the git commit and the autocrank version.

### Labels: whether an outcome held up

A separate program, the **labeler**, decides later whether a run succeeded. It writes label files and never
edits run rows. For a referee run, the labels are:

- `confirmed`: a later independent referee on the same claim hash, or the owner's sign-off, agreed with the
  verdict.
- `overturned`: a later referee or the owner disagreed, or a card that passed turned out to be wrong.
- `gaps_real`: the run returned GAP, and fixing the listed gaps led to a new version that passed. A GAP
  verdict that found real gaps counts as a success.
- `pending`: no independent signal yet.

Check runs are labelled mechanically from the receipt. A label backed by a check result counts for more than
one model agreeing with another.

### Capture, in order of preference

1. autocrank's own referee and pipeline commands, which start agents as fresh processes, write the row as
   soon as they record the receipt. This needs a small change to autocrank.
2. A Claude Code hook that fires when a subagent finishes. It sums token usage from the subagent's
   transcript and writes a row.
3. Claude Code's OpenTelemetry export, as a cross-check. It has to be matched to tasks by time, so it is
   less precise.

### Report

For each task type, model and effort setting: the number of runs, the success rate with a Wilson interval,
median and p90 cost, cost per success, and the **cost-quality frontier**, which drops any setting that
another beats on both cost and success rate. All of this is also broken down by card difficulty, so that a
cheap setting can't look good just because it got the easy cards.

### Routing, later

A routing policy says which model and effort setting handles each task. It would be a checked-in
`routing.toml`, changed only with the owner's approval, and about 10–20% of runs would try a non-default
setting to keep the data fresh.

### Phases

The phases were: backfill the hand measurements; capture rows automatically; build a calibration set of
about 10 cards whose correct verdicts are known, including one or two with planted flaws; then the labeler,
the report, routing, and extending the ledger to every task.

## What the experiment changed in that proposal

Building `runs.csv` by hand ran into each problem below, and each one changes v1.

| What happened | Change to the plan |
|---|---|
| A fix is worth nothing until a referee passes it, and the referee cost more than the fix. | Group runs into **episodes**. An episode covers one gap on one card, from the first fix until a PASS or until the owner abandons it. Cost per success is summed over the whole episode, referee runs included. |
| Haiku charges more per token for requests whose prompt is over 100K tokens, and prices change over time. | Store **token counts per request** instead of v1's `cost_usd`. Compute cost when reading, from a dated price table. |
| About 38k tokens of Claude Code's system prompt and tool definitions are re-read on every request. That is roughly a third of each agent's weighted spend. | Record the harness, its version, its mode (subagent or `claude -p`) and this overhead, so runs under different harnesses aren't compared as if they were equal. |
| Two runs had to be excluded. | Add `included` and `exclusion_reason`. Never delete a row; leave it out of the estimates instead. |
| With one referee verdict per fix, we can't tell fixer quality apart from referee noise. | Link every referee run to the fix it judged (`judges_run`), and allow several referee verdicts per claim hash. |
| The pass rate depended on whether the gap report already spelled out the fix. | Record difficulty features for each episode: how many gaps were listed, whether the fix needs a new excerpt or definition, and how long the proof is. |
| Agents self-verified excerpts, made a stray tool call and had commands refused. | Add `policy_flags`. A run that breaks a hard rule counts as a failure, whatever its verdict. |

## Schema v2: one file per run, token counts instead of dollars

As in v1, each run writes one file to `.ledger/runs/<utc>-<uuid>.json` in the workspace, and the labeler
writes to `.ledger/labels/`.

v2 adds these fields: `episode_id` and `attempt`, `role`, `judges_run`, token usage per request, `harness`,
`prompt_hash` (a hash of the prompt template), `workspace_id`, `included`, `policy_flags` and episode
difficulty. It drops `cost_usd`.

The token counts in the example come from the Sonnet fix of `serre-torus-structure`. The ids, timestamp,
difficulty values and policy flag are only illustrations, and the per-request array is cut short.

```jsonc
{
  "schema": 2,
  "run_id": "2026-12-08T07-41-12Z-af3625",
  "workspace_id": "c1f0…",         // random id per workspace
  "episode_id": "kott/serre-torus-structure/gap-1",
  "attempt": 1,
  "task_type": "gap_fix",          // referee | gap_fix | falsify | develop | decompile | manuscript_verify
  "role": "fix",                   // fix | referee | check
  "judges_run": null,              // referee rows: run_id of the fix judged
  "invocation": "subagent",        // referee_run | cook | subagent | manual
  "thread": "kott", "card": "serre-torus-structure",
  "claim_hash_before": "…", "claim_hash_after": "…",
  "model": "claude-sonnet-5-5",
  "effort": "default",             // reasoning effort setting
  "harness": { "name": "claude-code", "version": "2.1.339",
               "mode": "subagent", "overhead_tokens": 38000 },
  "prompt_hash": "sha256:…",
  "usage": { "requests": 8, "tool_calls": 13,
             "input": 18, "cache_write": 60394,
             "cache_read": 352383, "output": 8546,
             // each entry: [input, cache_write, cache_read, output]
             "per_request": [[2,41210,0,611], …] },
  "wall_ms": 71200,
  "raw_outcome": "edited",         // as produced, before labelling
                                   // fix: edited | no_change | error
                                   // referee: PASS | GAP | FAIL
  "policy_flags": ["self_verified_excerpt"],
  "included": true, "exclusion_reason": null,
  "difficulty": { "gaps_listed": 2, "needs_new_excerpt": true,
                  "proof_chars": 4810,
                  "n_deps": 3 },           // cards it depends on
  "git_sha": "…", "autocrank_version": "…"
}
```

## Estimates: a pass rate and a cost per attempt for each cell, combined at the end

Estimates are kept per **cell**. A cell is one combination of task type, role, model, effort, harness mode
and prompt hash. Difficulty is a breakdown within a cell, not part of its key, so that cells don't split into
tiny samples too soon.

Kept per cell and updated as each run arrives:

- **Pass rate**, as the two counts of a Beta(α, β) distribution: add 1 to α for each success and 1 to β for
  each failure. Successes are runs labelled `confirmed` or `gaps_real`. A run with a policy flag counts as a
  failure.
- **Tokens per run** for each kind of token: the count n, Σ log x and Σ (log x)². These fit a log-normal
  distribution, which gives the median and p90.
- **Referee agreement**: how many claim hashes have two or more verdicts, and how many of those agree.

What gets reported:

- **Cost per closed gap** = expected (fix + referee) cost per attempt ÷ *p*, where *p* is the mean pass rate
  from the cell's Beta counts. The interval comes from the same distribution. The worked estimate in the
  experiment section is this formula with n = 5.
- **Ageing.** A new model id or prompt hash starts a new cell, because old data says nothing about the new
  setting. Within a cell, an optional half-life (for example 90 days) gives older runs less weight as the
  harness drifts.
- **Small samples.** Show an interval next to every rate, and don't recommend a routing change until the
  intervals separate. On five cards, Sonnet's 4/5 has a Wilson 95% interval of about 0.38–0.96.

## The running database lives on each user's machine

autocrank runs only on users' own machines for now, so each user's own estimates come first. Pooled data is
optional. Everything in this section stays on the user's machine.

1. **Capture.** A Claude Code hook that fires when a subagent finishes, or autocrank's own referee command,
   sums the token usage and writes the run file. This automates what `build_runs.py` did by hand.
2. **Index.** `autocrank ledger sync` loads new run and label files into a SQLite index. The index can be
   rebuilt from the files at any time, and git ignores it.
3. **Estimate.** Each new row updates its cell's counts and token statistics. Cost is priced when read, from
   the dated price table `prices.toml`.
4. **Report.** `autocrank ledger report` and a workbench panel show cost per success with intervals, and the
   cost-quality frontier for each task.

Tables:

- `runs`: one row per run file, with token usage per request in its own table.
- `labels`: one per run once known, with its source (check, owner or model).
- `episodes`: built from the runs, with total cost, number of attempts and final outcome.
- `prices`: rates per model and price tier, each with `valid_from`, so a run can be priced at the rates of
  its day or at today's.
- `cells`: the running counts and statistics described above.

Run and label files belong to the workspace. Commit them if the team shares a repo, as sempliner does. The
SQLite index goes in `~/.local/share/autocrank/ledger.sqlite`, so one user's estimates cover all their
workspaces, and each row keeps its `workspace_id`. The first data in it is `runs.csv`. Its 32 rows
(15 fixes, 15 referee verdicts and the two excluded runs) become runs with `invocation: "manual"`.

## Sharing data: opt-in, reviewed before sending, anonymous by default

Users can pool their ledgers into a shared public dataset, to get estimates for settings they haven't tried.
Nothing leaves a machine unless its user exports a file, reads it and sends it. No hosted service is needed
at first.

### Three sharing levels

| Level | Contains | Leaves out | Use |
|---|---|---|---|
| 1 · Totals | Each cell's counts and token statistics only | Every run, card and timestamp | Lowest risk. Enough for pass rate and cost per cell. |
| 2 · Anonymous runs (default) | Run rows with model, harness, usage, outcome, label source, difficulty in coarse buckets, and the week rather than the time | Thread, card, claim hash, file paths, git remote, usernames, prompts, proof text, verdict notes | Lets the pool estimate how difficulty affects results, and spot outliers. |
| 3 · Public card identity | Level 2, plus the hash of the source PDF and the claim hash, for public papers only | The same personal fields as level 2 | Shows whether referees agree across users on the same claim, which is the strongest quality signal. |

Each export is filed under an **install id**: a random UUID created at the first export. It isn't tied to an
account or an email address, and the user can change it.

### Flow

1. **Export.** `autocrank ledger export --level 2` writes `contrib-<date>.json` and prints a plain summary of
   what is in it.
2. **Review.** The user reads the file. `--preview` shows the export without saving it, and `--omit` drops
   fields.
3. **Submit.** The user opens a pull request that adds the file to a public dataset repo under
   `contrib/<install-id>/`. The repo's host is still to be decided. Automated checks there validate the
   schema.
4. **Pool.** An aggregator script publishes `estimates.json` with each dataset release.
   `autocrank ledger pull-priors` downloads it, and only when the user runs it.

Nothing is sent until the user acts, and data leaves only in the user's own pull request.

### Rules for the pool

- **Withdrawal**: deleting `contrib/<install-id>/` removes everything one install sent.
- **Duplicates** are removed by `run_id`, so sending the same export twice does no harm.
- **Each contributor's weight is capped** in each cell, for example at 25% of the cell's weighted run count,
  so one heavy user can't set the defaults for everyone.
- **Labels are weighted by source**: one backed by a check or by an owner counts for more than one model
  agreeing with another. Each source is reported separately.
- **Licence**: submitted rows are CC0. The export summary says so before anything is sent.

### Mixing pooled and local estimates

The pooled estimate counts as a prior worth at most *k* local runs, for example k = 10. If the pool reports a
pass rate p̂, the local cell starts at Beta(k·p̂, k·(1−p̂)), and local results are added to it. After a few
dozen local runs, the user's own data dominates.

Pooled estimates only feed suggestions in the workbench and the report. autocrank never switches models on
its own, and no referee prompt ever includes ledger data, so referees stay blind.

If pull requests become too much work, the dataset could later take uploads over HTTPS. The upload would
carry the same file, after the same review by the user.

## Phases: backfill is nearly done, capture is next

| Phase | Deliverable | Done when |
|---|---|---|
| 0 · Backfill | Turn `runs.csv` into 32 v2 run files grouped into episodes | The experiment's chart can be redrawn from `.ledger/` |
| 1 · Capture | A Claude Code hook in `.claude/settings.json` that runs when a subagent finishes, using the logic of `build_runs.py`. Also rows written by `autocrank referee run` | Every new fix and referee run writes a row with no manual step |
| 2 · Calibration | The experiment's follow-ups, run through the ledger: 2–3 referee verdicts per fix; a second attempt after each GAP, to measure the pass rate on retries; and a referee made as one API call with the packet and no tools, which avoids the harness overhead | We know how often referees agree, and how many attempts each tier needs |
| 3 · Labeler and index | Labels from later receipts, owner sign-offs (`autocrank verify`) and check results. The SQLite index with running cells | Labels and estimates update on `ledger sync` |
| 4 · Report | CLI table and workbench panel: cost per success, intervals, frontier | The owner can pick a routing policy from one table |
| 5 · Export | `ledger export` with levels, preview and omit. A dataset repo with schema checks | A second user can send a level 2 file in under five minutes |
| 6 · Pool and route | Aggregator, `estimates.json`, `pull-priors`, and suggested `routing.toml` changes for the owner to review | Default routing is backed by local and pooled data |

The calibration set from v1, about 10 cards whose correct verdicts are known, belongs in phase 2. Phases 0–2
pay off even if nothing after them ships: they replace hand measurement and answer the experiment's open
question about referee noise.

## Risks and guardrails

- **Goodhart's law.** If success means agreeing with the previous referee, a referee that passes everything
  looks good. Weight check and owner labels above model agreement, and keep cards with planted flaws in the
  calibration set.
- **A wrong PASS costs more than a wasted GAP.** A wrong PASS lets errors into every card that depends on it,
  while a wrong GAP only costs a retry. Count an overturned PASS heavily, and keep the referee on Opus until
  the agreement data says otherwise.
- **Prompt and harness drift.** A new prompt hash or harness mode starts a new cell. Don't pool data across
  them.
- **Identifying contributors.** Unusual timestamps or difficulty values could single someone out. Bucket the
  features, report dates by week, and default to level 2. Offer level 3 only for public papers.
- **Bad submissions.** Validate the schema, reject implausible values (such as token counts that don't fit
  the request count, or unknown model ids), cap each contributor's weight, and have a person review each
  pull request.
- **Blindness.** Ledger data never goes into a referee prompt.

## Open questions for the owner

1. Should the ledger format and `ledger export` go into autocrank itself now? We recommend it, since every
   user would need them. The hook could stay in this repo until then.
2. Who hosts the dataset repo, runs the aggregator and reviews contributions?
3. Is CC0 acceptable for submitted rows, or is CC-BY with an attribution line better?
4. Should level 3 sharing be offered at launch, or only once enough users work on the same papers for
   agreement data to be useful?
5. Which cards should form the calibration set, and are we willing to plant one or two broken proofs in it?
6. Cost is now computed from token counts when read. Do users on a flat-rate Claude plan, rather than API
   billing, also want a view in tokens only?
