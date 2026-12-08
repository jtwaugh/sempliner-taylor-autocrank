# sempliner-taylor-autocrank

An [`autocrank`](AGENTS.md) workspace for decompiling and checking two preprints by
J. Sempliner and R. Taylor, one claim at a time:

| Source | Paper | Thread |
| --- | --- | --- |
| `kott5` | *Cocycles for Kottwitz Cohomology* (110 pp) — [PDF](https://virtualmath1.stanford.edu/~rltaylor/kott5.pdf) | [`threads/kott`](threads/kott) |
| `shim2` | *On the Formalism of Shimura Varieties* (83 pp) — [PDF](https://virtualmath1.stanford.edu/~rltaylor/shim2.pdf) | [`threads/shim`](threads/shim) |

Each paper is broken into atomic **cards**: claims, definitions and examples. Every claim has
bound computational checks (Python, plus Lean 4 where possible) and must pass a **blind referee**:
a fresh model context with no chat history audits the proof. Statements, proofs and checks are
hashed into a Merkle tree, so editing a card or one of its dependencies marks everything
downstream stale until it is checked and refereed again.

## Layout

```
project.toml              workspace config and check runners
AGENTS.md / CLAUDE.md     rules for agents working in the repo
threads/<thread>/
  cards/*.md              atomic cards (Statement/Proof are hashed, Notes are not)
  checks/                 falsification, sanity and formal-proof scripts bound to cards
  conventions.toml        notation and KaTeX macros, mapped to the paper's notation
  routes.toml             active strategies and logged dead ends
  notes/                  scratch work and manuscripts
library/
  index.toml              registered sources with SHA-256 of each PDF
  excerpts/               verbatim theorem excerpts, read visually from rendered pages
.evidence/                CLI-written receipts: check runs, referee verdicts, statement locks
docs/run-ledger-plan.md   proposal: learn per-task model routing from cost per success
```

The source PDFs (`library/blobs/`) and their text caches are gitignored. Fetch them from the links
above; `library/index.toml` records their hashes.

## Working in the repo

Install `autocrank` and the math tools it uses (`python3`, `lean`, `pdftoppm`, and so on).

```sh
autocrank next                    # bottom-up frontier of unblocked cards
autocrank check                   # schema, reference and DAG validation
autocrank context kott [card]     # compact view of a thread or card
autocrank run-check kott <card>   # run a card's bound checks
autocrank referee run kott <card> --driver claude-code   # blind referee in a fresh process
autocrank serve                   # live browser workbench
```

Hard rules (all in [AGENTS.md](AGENTS.md)): never hand-edit `.evidence/`, never referee a card in
the same session that edited it, and never change a statement-locked card without explicit
approval. Claude Code skills live in `.claude/skills/`: `/autocrank-orient`,
`/autocrank-decompile` and `/autocrank-referee`.

## Branches

- `master`: the main line of work. Opus gap fixes and blind referee verdicts for the `kott` frontier.
- `exp-sonnet`: a model comparison. It restores the pre-fix baseline for five `kott` gap cards,
  has Sonnet fix them, and has Opus referee the fixes blind. `experiments/` holds token-attribution
  reports and the script that produced them.
- `exp-haiku`: the same comparison with Haiku. It starts from the same pre-fix baseline for the five
  `kott` gap cards, has Haiku fix them, and has Opus referee the fixes blind. The three-way results are
  in [`docs/experiments/2026-12-08-gap-fix-model-tiers`](docs/experiments/2026-12-08-gap-fix-model-tiers).
