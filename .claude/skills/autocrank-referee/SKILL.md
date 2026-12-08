---
name: autocrank-referee
description: "Run a strict blind adversarial referee pass on an autocrank claim card using a fresh zero-history context and record the Merkle-bound verdict."
---

# Blind Adversarial Referee (`autocrank`)

Use this skill to audit a claim card's proof adversarially without confirmation bias.

## Hard rule

Never grade a proof you drafted or edited in the current conversation history.
The referee MUST run in a fresh zero-history process or subagent and see ONLY the blind prompt packet.

## Steps

0. **Shell check:** If `autocrank` is not on `PATH` and both `flake.nix` and `nix` are present, prefix commands below with
   `direnv exec .` (if `.direnv/` + `direnv` exist) or `nix develop --command` (use `bash -c '...'` when piping verdicts on stdin).
1. Run `autocrank referee precheck <thread> <claim>` to catch mechanical blockers first
   (missing checks, `sorry` markers, unverified excerpts, or broken links).
2. Choose the strongest isolated execution path:
   - **Preferred (external CLI/API configured):** check `autocrank doctor`; if a cross-family driver
     is available, run `autocrank referee run <thread> <claim> --driver <driver>`.
   - **Harness-native (Claude Code / Antigravity without separate CLI):**
     a. Generate the blind prompt packet (automatically strips unhashed `## Notes` and route history):
        `autocrank prompt referee <thread> <claim>`
     b. Spawn a **fresh, zero-history, read-only subagent** and pass ONLY that prompt packet.
        Instruct the subagent to return a bug-report-only audit ending with the fenced `autocrank-verdict` block
        (`VERDICT: PASS`, `GAP`, or `FAIL`). Do not give it our scratch notes or chat history.
     c. Pipe the subagent's verdict output directly into:
        `autocrank referee record <thread> <claim> --reviewer "<model-or-harness>"`
3. Never rewrite the proof inside the referee step. If the verdict is `GAP` or `FAIL`, present the
   concrete defects so the author or a separate development turn can address them.
