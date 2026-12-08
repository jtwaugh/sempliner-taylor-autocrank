---
name: autocrank-orient
description: "Orient cheaply in an autocrank mathematics repository using autocrank check, autocrank status, and autocrank context; summarize active blockers, open questions, and recommend the next concrete step."
---

# Orient in an `autocrank` workspace

Use this skill at the start of a session or before switching threads/cards.
Stay read-only during orientation unless the user asks for an edit.

## Steps

1. **Shell check:** If `autocrank` is not on `PATH` and both `flake.nix` and `nix` are present, prefix
   `autocrank` commands with `direnv exec .` (when `.direnv/` exists and `direnv` is installed) or
   `nix develop --command` (e.g. `nix develop --command autocrank check`). On non-Nix machines, run `autocrank` directly.
2. Run `autocrank check`, `autocrank next`, and `autocrank status` from the repository root.
3. For the active thread (or a specific card), run `autocrank context <thread> [card]`
   instead of reading every card file by hand.
4. Check `threads/<thread>/routes.toml` and any open `?` questions in `threads/<thread>/notes/scratch.md`.
5. Report concisely:
   - Current epistemic state of active cards and any structural/taint blockers.
   - Logged dead ends or source errata so we do not repeat refuted work.
   - The single highest-leverage next action (e.g. falsify, formal check, blind referee, or decompile next section).
