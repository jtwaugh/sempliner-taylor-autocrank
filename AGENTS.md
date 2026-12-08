# sempliner — Agent Instructions (`autocrank`)

This repository is managed by `autocrank`. All epistemic claim states are derived from
SHA-256 Merkle hashes and CLI-owned receipts in `.evidence/`.

## Environment & workspace navigation

- **Running `autocrank` and math tools (Nix + non-Nix safe):**
  1. If `autocrank` and the needed math/PDF tools (`python3`, `lean`, `sage`, `gp`, `pdftoppm`, `pdftotext`, `pdflatex`, `typst`) are already on `PATH`, run `autocrank ...` directly.
  2. Otherwise, if `flake.nix` is present **and `nix` is installed**:
     - If `.direnv/` exists and `direnv` is on `PATH`, prefer `direnv exec . autocrank ...` (fast cached project shell).
     - Otherwise run `nix develop --command autocrank ...` (or `nix develop --command bash -c '...'` for pipelines/heredocs).
     - Always run `run-check`, `source add`, `source render-page`, and `compile-pdf` through the project shell whenever those runners live in `flake.nix`. Do not install packages globally.
  3. On non-Nix machines (`nix` not installed), ignore `flake.nix`/`.envrc` and use native `autocrank` and local runners directly.
- **Directory map:**
  - `project.toml` — project config, runners, optional `theme = "balmer"`
  - `threads/<thread>/claims/*.md` — atomic claim cards (`## Statement` + `## Proof` hashed; `## Notes` unhashed)
  - `threads/<thread>/conventions.toml` — thread notation, KaTeX macros, and `source_notation` mappings
  - `threads/<thread>/routes.toml` — active strategies and logged dead ends
  - `threads/<thread>/checks/` & `formal/` — Python/Sage/PARI/Lean 4 checks bound in claim frontmatter
  - `threads/<thread>/notes/` — `scratch.md` and full `.tex`/`.typ` manuscripts
  - `library/index.toml` & `library/excerpts/` — registered papers and verified theorem excerpts
  - `.evidence/` — CLI-owned JSON receipts (read-only for agents)
- **Live browser sync:** The user may already have `autocrank serve` open beside you. Your file edits
  and CLI receipt updates sync to the browser automatically; do not start another server unless asked.

## Hard rules

1. **Never edit `.evidence/` directly.** Only `autocrank run-check`, `autocrank referee run/record`,
   `autocrank manuscript verify`, and `autocrank verify` write receipts.
2. **Orient cheaply at session start:** run `autocrank context <thread> [claim]` (instead of reading
   every file manually) and `autocrank check` to see active claims, blockers, conventions, and dead ends.
3. **Never self-referee in the same chat session:** if you drafted or edited a claim in the current
   conversation, do NOT grade your own proof with `autocrank referee record --verdict PASS`. Always
   run `autocrank referee run <thread> <claim> --driver <driver>` (fresh process, zero chat history)
   or pass `autocrank prompt referee <thread> <claim>` to a fresh zero-history subagent.
4. **Two-stage funnel and clean card titles:** keep rough brainstorming, heuristics, and half-baked
   hunches in `threads/<thread>/notes/scratch.md` or a claim's unhashed `## Notes` section. Promote to
   `claims/` via `autocrank new-claim` only once a statement is concrete enough to falsify. Keep card
   titles in clean prose (put dense formulas and heavy TeX inside `## Statement`, not the title).
5. **Preserve working intuition before ending a chat:** `## Statement`, `## Proof`, and `proof_file`
   are Merkle-hashed; `## Notes` is excluded. Before closing a long chat, distill key heuristics, source
   errata, or open `?` questions into `## Notes` or `notes/scratch.md` so the next session inherits intuition.
6. **Use CLI helpers for metadata & links:** follow `threads/<thread>/conventions.toml` and use
   `autocrank link`, `autocrank convention add`, and `autocrank claim set-lifecycle` instead of
   hand-editing TOML frontmatter arrays.
7. **Honest source provenance & visual reading:** register papers via
   `autocrank source add <arxiv-id|https://...pdf|local.pdf>` (or discover verbatim arXiv theorems with
   `autocrank source find-theorem "<statement>"`). For dense PDFs without `.tex`, render pages with
   `autocrank source render-page <source> <pages> --dpi 180` and read the PNGs visually rather than
   trusting `pdftotext`. Capture load-bearing statements with a single-quoted heredoc so TeX backslashes
   are never shell-escaped: `autocrank source add-excerpt <source> "<title>" --pages "..." --stdin <<'EOF'`.
8. **Separate check scopes & Lean axiom hygiene:** tag scripts in claim frontmatter as `falsification`
   (actively tries to break the claim on small/boundary/non-abelian cases), `sanity` (auxiliary check),
   or `formal_proof` (Lean 4 target; forbid `sorry`/`admit`/custom axioms and verify `#print axioms`
   stays within `propext`, `Quot.sound`, `Classical.choice`).
9. **Log dead ends, parked routes, and source typos:** whenever an approach stalls or a paper has a
   printed typo, record the concrete obstruction or counterexample in `routes.toml` via
   `autocrank route add/set` and in the affected claim's `## Notes`.
10. **Whole-manuscript seam check:** before sharing or submitting a `.tex`/`.typ` writeup, run
    `autocrank manuscript precheck <thread> notes/<paper>.tex` and
    `autocrank manuscript verify <thread> notes/<paper>.tex` to audit the standalone draft with zero
    claim-card side context.

## Workflows & repo skills

Portable skills are installed in both `.claude/skills/` (Claude Code) and `.agents/skills/` (Antigravity):

- **`autocrank-orient`** (`/autocrank-orient`): Run `autocrank check` and `autocrank context <thread>`,
  surface active blockers and open `?` questions, and recommend the next claim or action.
- **`autocrank-decompile`** (`/autocrank-decompile`): Paper Decompilation mode — ingest a PDF/arXiv paper,
  render dense pages visually, build a refactored `conventions.toml` Rosetta stone with `--source-notation`,
  save verbatim excerpts via `--stdin`, split into atomic prose-titled cards, and bind Lean 4 + Python checks.
- **`autocrank-referee`** (`/autocrank-referee`): Blind Adversarial Referee — run prechecks, invoke a fresh
  zero-history reviewer (`autocrank referee run` or `autocrank prompt referee` in a fresh read-only subagent),
  and record the verdict via `autocrank referee record`.

### Original research loop

- **Scout:** Run `autocrank context <thread>` first so you do not repeat logged dead ends. Map 3 to 5
  candidate routes in `notes/scratch.md` (`autocrank route add`) with cheapest falsification tests.
- **Falsify:** Try to break the claim on small, boundary, or degenerate cases. Bind a runnable script
  under `threads/<thread>/checks/` with `kind = "falsification"` and run `autocrank run-check`.
- **Develop:** Develop the proof in `## Proof` (or `proof_file` `.tex`, or `formal/*.lean`), then run
  `autocrank check` and `autocrank run-check <thread> <claim>`.
- **Referee (fresh context ONLY):** Run `autocrank-referee` — bug-report-only review, never rewrite.
