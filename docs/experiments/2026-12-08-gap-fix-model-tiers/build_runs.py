"""Build runs.csv for the three-way gap-fix experiment from subagent transcripts.

Per-request dollar cost uses Anthropic first-party prices (cached 2026-11-03):
  Opus 5.5   in $4.00  out $20.00  cache read $0.20
  Sonnet 5.5 in $2.00  out $10.00  cache read $0.10
  Haiku 5.5  in $0.10  out $0.50   (prompts >100K tokens: $0.50 / $2.50)
Cache writes assumed at 1.25x base input; Haiku cache reads assumed 0.05x base.
"""
import csv, json, sys, datetime, collections

SUB = "/Users/njh/.claude/projects/-Users-njh-Documents-claude-work-sempliner/3c98ce13-ea16-4547-b6c6-9c735df9d344/subagents/agent-{}.jsonl"
PRICES = {  # in, out, cache_read, cache_write per MTok
    "claude-opus-5-5": (4.0, 20.0, 0.20, 5.0),
    "claude-sonnet-5-5": (2.0, 10.0, 0.10, 2.5),
    "claude-haiku-5-5": (0.10, 0.50, 0.005, 0.125),
}
HAIKU_LONG = (0.50, 2.50, 0.025, 0.625)

RUNS = [  # fixer, card, role, agent id, verdict, note
    ("opus", "ext-uniqueness", "fix", "a75e6b45aaac9abae", "", ""),
    ("opus", "glob-loc-intersection", "fix", "a2daddf69b2e5bf40", "", ""),
    ("opus", "t2-t3-h1-vanishing", "fix", "a99a9b77d4207e1ad", "", ""),
    ("opus", "place-lattice-coinvariants", "fix", "a46ef4a489c701912", "", ""),
    ("opus", "serre-torus-structure", "fix", "ae9a7a9e2ef0eefa4", "", ""),
    ("opus", "ext-uniqueness", "referee", "a120e20dea91b0595", "PASS", ""),
    ("opus", "glob-loc-intersection", "referee", "a1f86ff862bb304ea", "PASS", ""),
    ("opus", "t2-t3-h1-vanishing", "referee", "a0b046d0777479633", "PASS", ""),
    ("opus", "place-lattice-coinvariants", "referee", "a4a287153553d692e", "FAIL", "excluded: before approved statement deletion"),
    ("opus", "place-lattice-coinvariants", "referee", "a63d6acf538a137a4", "PASS", "after approved statement deletion"),
    ("opus", "serre-torus-structure", "referee", "a38edfd571e5c6463", "PASS", ""),
    ("sonnet", "ext-uniqueness", "fix", "ae0be7d0ee190d368", "", ""),
    ("sonnet", "glob-loc-intersection", "fix", "af7ef5e56521143ef", "", ""),
    ("sonnet", "t2-t3-h1-vanishing", "fix", "ab2cf2874a84c4c54", "", "excluded: baseline leaked Opus excerpts (setup error)"),
    ("sonnet", "t2-t3-h1-vanishing", "fix", "abf4f4d165cd9549b", "", "clean rerun"),
    ("sonnet", "place-lattice-coinvariants", "fix", "a6c6a5eb6750e7506", "", ""),
    ("sonnet", "serre-torus-structure", "fix", "af3625d2e8c7cd6f4", "", ""),
    ("sonnet", "ext-uniqueness", "referee", "a98d349eb91c63270", "PASS", ""),
    ("sonnet", "glob-loc-intersection", "referee", "ad260991f49dce444", "PASS", ""),
    ("sonnet", "t2-t3-h1-vanishing", "referee", "a5048dca37279b77b", "PASS", ""),
    ("sonnet", "place-lattice-coinvariants", "referee", "a78a1865635114758", "PASS", ""),
    ("sonnet", "serre-torus-structure", "referee", "aa4833e3bc13aa23e", "GAP", ""),
    ("haiku", "ext-uniqueness", "fix", "acf1007418277876d", "", ""),
    ("haiku", "glob-loc-intersection", "fix", "a8b1200cf17d9c3dd", "", ""),
    ("haiku", "t2-t3-h1-vanishing", "fix", "ae75ba6afa07aabb1", "", ""),
    ("haiku", "place-lattice-coinvariants", "fix", "a81b2a504cf5fcc5b", "", ""),
    ("haiku", "serre-torus-structure", "fix", "a20f3792103e0b57c", "", ""),
    ("haiku", "ext-uniqueness", "referee", "a0cfd32c3895666f2", "PASS", ""),
    ("haiku", "glob-loc-intersection", "referee", "ab346ae18409e792e", "GAP", ""),
    ("haiku", "t2-t3-h1-vanishing", "referee", "afa798f7b928650c1", "GAP", ""),
    ("haiku", "place-lattice-coinvariants", "referee", "add82af3840b4aff6", "PASS", ""),
    ("haiku", "serre-torus-structure", "referee", "a42fe054ae6a16b03", "GAP", ""),
]


def measure(agent):
    reqs = collections.OrderedDict()
    ts = []
    tools = 0
    for line in open(SUB.format(agent)):
        d = json.loads(line)
        if d.get("timestamp"):
            ts.append(d["timestamp"])
        if d.get("type") != "assistant":
            continue
        m = d["message"]
        rid = d.get("requestId") or m.get("id")
        r = reqs.setdefault(rid, {"usage": {}, "model": m.get("model")})
        r["usage"] = m.get("usage") or r["usage"]
        tools += sum(1 for b in m.get("content") or [] if b.get("type") == "tool_use")
    out = dict(requests=len(reqs), tool_calls=tools, input_uncached=0, cache_write=0, cache_read=0,
               output=0, usd=0.0, model=None)
    for r in reqs.values():
        u = r["usage"]
        i, cw, cr, o = (u.get(k, 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
        model = r["model"]
        out["model"] = model
        p = PRICES[model]
        if model == "claude-haiku-5-5" and i + cw + cr > 100_000:
            p = HAIKU_LONG
        out["usd"] += (i * p[0] + o * p[1] + cr * p[2] + cw * p[3]) / 1e6
        out["input_uncached"] += i; out["cache_write"] += cw; out["cache_read"] += cr; out["output"] += o
    t = sorted(ts)
    f = lambda s: datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    out["wall_s"] = round((f(t[-1]) - f(t[0])).total_seconds(), 1) if len(t) > 1 else 0
    out["usd"] = round(out["usd"], 4)
    return out


if __name__ == "__main__":
    dest = sys.argv[1]
    rows = []
    for fixer, card, role, aid, verdict, note in RUNS:
        m = measure(aid)
        rows.append(dict(fixer=fixer, card=card, role=role, model=m["model"], verdict=verdict,
                         included=("excluded" not in note), note=note, agent_id=aid,
                         **{k: m[k] for k in ("requests", "tool_calls", "input_uncached", "cache_write", "cache_read", "output", "usd", "wall_s")}))
    with open(dest, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    # per-fixer summary over included runs
    S = collections.defaultdict(lambda: collections.Counter())
    for r in rows:
        if not r["included"]:
            continue
        s = S[r["fixer"]]
        s[r["role"] + "_usd"] += r["usd"]
        s[r["role"] + "_out"] += r["output"]
        if r["role"] == "referee":
            s["n"] += 1; s["pass"] += r["verdict"] == "PASS"
    for k, s in S.items():
        tot = s["fix_usd"] + s["referee_usd"]
        print(f"{k:7s} fix=${s['fix_usd']:.3f} referee=${s['referee_usd']:.3f} total=${tot:.3f} pass={s['pass']}/{s['n']} $/pass={tot/max(s['pass'],1):.3f} fix_out={s['fix_out']}")
