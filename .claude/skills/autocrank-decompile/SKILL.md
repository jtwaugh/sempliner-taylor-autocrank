---
name: autocrank-decompile
description: "Decompile a dense mathematics paper (PDF or arXiv source) into autocrank conventions with source_notation mappings, verbatim excerpts, atomic prose-titled claim cards, and runnable Lean 4 or Python falsification checks."
---

# Paper Decompilation (`autocrank`)

Use this skill when unpacking a dense theorem/lemma chain from a PDF or arXiv paper into
atomic, Merkle-tracked claim cards with refactored notation and machine-checked evidence.

## Steps

0. **Shell check:** If `flake.nix` and `nix` are present and `autocrank`, `pdftoppm`, `python3`, or `lean` are not on `PATH`,
   run commands inside the project shell (`direnv exec . autocrank ...` if `.direnv/` + `direnv` exist, else
   `nix develop --command autocrank ...` or `nix develop --command bash -c '...'` for heredocs). On non-Nix machines, run natively.
1. **Ingest the source:**
   - Register the paper with `autocrank source add <arxiv-id|https://...pdf|local.pdf> --id <slug> --citation "..."`.
   - If the paper only has a PDF (no arXiv `.tex`), render target pages to PNG:
     `autocrank source render-page <slug> <page-or-range> --dpi 180`
   - Visually inspect the rendered PNGs directly. Never trust `pdftotext` alone for subscripts, accents, or commutative diagrams.
2. **Build the notation Rosetta stone (`conventions.toml`):**
   - If the paper's notation is overloaded or hard to read, introduce clean canonical symbols in `conventions.toml`
     and record the paper's original symbol via `--source-notation`:
     `autocrank convention add <thread> <key> --symbol '$...$' --def '...' --source-notation '<paper symbol and section>'`
   - Keep definitions crisp and verify KaTeX syntax (avoid invalid brace-less superscripts like `\,^{(x)}`; use `\,{}^{(x)}`).
3. **Capture verbatim load-bearing excerpts:**
   - Always use `--stdin` with a single-quoted heredoc so TeX escapes (`\beta`, `\tau`, `\rho`) are never mangled:
     ```bash
     autocrank source add-excerpt <slug> "<Section & lemma title>" --pages "77-83" --stdin <<'EOF'
     ...
     EOF
     ```
   - Once visually checked against the rendered PNGs, mark it verified: `autocrank source verify-excerpt <slug> <excerpt-slug>`.
4. **Split into atomic, prose-titled cards:**
   - Create one card per logical definition, lemma, or worked example:
     - `autocrank new-card <thread> "<clean prose title>" --kind definition` for multi-paragraph setups/constructions
     - `autocrank new-card <thread> "<clean prose title>"` (default `claim`) for theorems/lemmas
     - `autocrank new-card <thread> "<clean prose title>" --kind example` for worked computations/toy models
   - Keep titles readable in plain prose (no raw ASCII TeX clutter in titles); put exact formulas in `## Statement` / `## Definition` / `## Example` and `## Proof`.
   - Wire local or cross-thread dependencies (`other-thread/card`), excerpts, and conventions using `autocrank link <thread> <card> --dep ... --source <slug>#<excerpt> --conv ...`.
   - Lock fixed theorem statements against silent drift with `autocrank lock-statement <thread> <card>`.
5. **Bind computational falsification and/or formal Lean 4 checks:**
   - Write a fast Python script under `threads/<thread>/checks/` (`kind = "falsification"`) that tests the exact formula on
     non-trivial finite/non-abelian cases and explicitly checks any suspected paper typo.
   - Where an algebraic/cohomological identity can be isolated cleanly, write a standalone Lean 4 file (`checks/*.lean`,
     `kind = "formal_proof"`) with zero `sorry`/`admit`/custom axioms.
   - Run `autocrank run-check <thread> <claim>` and `autocrank check` to record receipts and verify DAG integrity.
6. **Log paper errata explicitly:**
   - If a formula in the printed paper has a typo or silent re-indexing, prove the discrepancy via counterexample or Lean witness
     and document the exact page/line discrepancy in the claim's `## Notes` (unhashed) and `routes.toml` if relevant.
