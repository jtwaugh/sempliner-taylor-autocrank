"""Token attribution for subagent transcripts.

Usage: python3 tokens.py LABEL=path.jsonl [LABEL=path.jsonl ...]

Per request (assistant API call, grouped by requestId) we read usage:
  input (uncached), cache_creation, cache_read, output.
Attribution:
  * output tokens of a request -> split across its content blocks by char length
    (thinking / text / each tool_use, categorized by the tool call).
  * cache_creation of request k is the context newly added since request k-1, i.e.
    mostly the tool results of request k-1 -> attributed to those tool calls (by
    result char length); the first request's creation goes to 'system+prompt'.
  * cache_read of request k re-reads all earlier context; we attribute it to every
    earlier chunk in proportion to that chunk's size ("carrying cost").
Weighted cost units use Anthropic's standard price ratios relative to base input:
  input 1.0, cache write 1.25, cache read 0.05, output 5.0 (Opus/Sonnet 5.5 price sheet; cache-write 1.25x assumed).
"""
import json, re, sys, collections

W = dict(inp=1.0, cw=1.25, cr=0.05, out=5.0)
PRICE_IN = {"claude-opus-5-5": 4.0, "claude-sonnet-5-5": 2.0, "claude-haiku-5-5": 0.10}  # $/MTok base input (cache write assumed 1.25x, read 0.05x, output 5x)


def categorize(block):
    t = block.get("type")
    if t == "thinking":
        return "reasoning (thinking)"
    if t == "text":
        return "final report / prose"
    if t != "tool_use":
        return "other"
    name, inp = block.get("name"), block.get("input", {})
    if name == "Bash":
        c = inp.get("command", "")
        writes = re.search(r"<<|>>|open\(", c) and len(c) > 300
        if writes and re.search(r"p\s*=\s*'[^']*cards/|cards/[^ ]*\.md'?\s*$|>> *threads/[^ ]*/cards/|cards && python3", c.split("\n")[0] + "\n" + "\n".join(c.split("\n")[1:3])):
            return "writing proof text (card edits)"
        if writes and re.search(r"checks/|\.py'", "\n".join(c.split("\n")[:3])):
            return "writing check code"
        if re.search(r"render-page|add-excerpt|verify-excerpt|source (list|show|find|search)|pdftotext|library/", c):
            return "source/PDF excerpting"
        if re.search(r"autocrank (run-check|check|referee precheck|link|route|lock)", c) or "precheck" in c:
            return "CLI gates (check/run-check/precheck/link)"
        if re.search(r"python3?\s|\.py\b", c) and "cat" not in c:
            return "running check code"
        if re.search(r"autocrank (context|next|status)|cat .*AGENTS|cat .*cards/|ls |wc ", c):
            return "orientation/reading"
        if re.search(r"cat .*checks/|sed -n .*checks/", c):
            return "reading check code"
        return "other shell"
    path = inp.get("file_path", "") or inp.get("path", "")
    if name == "Read":
        if path.endswith(".png"):
            return "source/PDF excerpting"
        if "/checks/" in path or "/formal/" in path:
            return "reading check code"
        return "orientation/reading"
    if name in ("Edit", "Write", "MultiEdit"):
        if "/checks/" in path or "/formal/" in path:
            return "writing check code"
        if "/cards/" in path:
            return "writing proof text (card edits)"
        if "/scratchpad/ex" in path:
            return "source/PDF excerpting"
        return "writing notes/other files"
    if name in ("Grep", "Glob"):
        return "orientation/reading"
    return f"tool:{name}"


def analyze(path):
    reqs = collections.OrderedDict()  # requestId -> dict(usage, blocks)
    results = {}  # tool_use_id -> chars
    order = []
    for line in open(path):
        d = json.loads(line)
        if d.get("type") == "assistant":
            m = d["message"]
            rid = d.get("requestId") or m.get("id")
            r = reqs.setdefault(rid, {"usage": {}, "blocks": [], "model": m.get("model")})
            r["usage"] = m.get("usage") or r["usage"]
            r["blocks"].extend(m.get("content") or [])
        elif d.get("type") == "user":
            c = d["message"].get("content")
            if isinstance(c, list):
                for b in c:
                    if b.get("type") == "tool_result":
                        cont = b.get("content")
                        if isinstance(cont, list):
                            n = sum(len(x.get("text", "")) if x.get("type") == "text" else 6000 for x in cont)
                        else:
                            n = len(str(cont))
                        results[b["tool_use_id"]] = n
    reqs = list(reqs.values())
    tot = collections.Counter()
    by_cat = collections.defaultdict(collections.Counter)
    chunks = []  # (cat, tokens) of context added so far, for carrying cost
    prev_tools = []
    for k, r in enumerate(reqs):
        u = r["usage"]
        inp, cw, cr, out = (u.get(x, 0) for x in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
        tot.update(inp=inp, cw=cw, cr=cr, out=out, requests=1)
        # carrying cost: attribute cache_read across earlier chunks by size
        csum = sum(t for _, t in chunks) or 1
        for cat, t in chunks:
            by_cat[cat]["cr"] += cr * t / csum
        # new context: creation + uncached input -> previous request's tool results
        new = cw + inp
        added = []
        if k == 0:
            added.append(("system+prompt", new))
        else:
            rs = [(categorize(b), results.get(b.get("id"), 0)) for b in prev_tools]
            s = sum(n for _, n in rs)
            # the previous request's own output is also part of the new context
            prev_out = reqs[k - 1]["usage"].get("output_tokens", 0)
            rest = max(new - prev_out, 0)
            added.append(("(prior output re-ingested)", min(prev_out, new)))
            if s:
                for cat, n in rs:
                    added.append((cat + " [result]", rest * n / s))
            else:
                added.append(("(misc/attachments)", rest))
        for cat, t in added:
            key = cat.replace(" [result]", "")
            by_cat[key]["cw"] += t
            chunks.append((key, t))
        # output split across blocks
        blocks = [b for b in r["blocks"] if b.get("type") in ("thinking", "text", "tool_use")]
        # visible blocks get ~chars/3.2 tokens; the remainder of output is hidden reasoning
        vis = [(b, len(json.dumps(b.get("input"))) / 3.2 if b.get("type") == "tool_use" else len(b.get("text", "")) / 3.2)
               for b in blocks if b.get("type") != "thinking"]
        V = sum(n for _, n in vis)
        scale = min(1.0, out / V) if V else 0
        for b, n in vis:
            by_cat[categorize(b)]["out"] += n * scale
            if b.get("type") == "tool_use":
                by_cat[categorize(b)]["calls"] += 1
        by_cat["reasoning (thinking)"]["out"] += max(out - V * scale, 0)
        prev_tools = [b for b in blocks if b.get("type") == "tool_use"]
    model = reqs[0]["model"] if reqs else None
    return tot, by_cat, model


def cost(c):
    return c["inp"] * W["inp"] + c["cw"] * W["cw"] + c["cr"] * W["cr"] + c["out"] * W["out"]


if __name__ == "__main__":
    grand = collections.defaultdict(collections.Counter)
    summary = []
    for arg in sys.argv[1:]:
        label, path = arg.split("=", 1)
        tot, by_cat, model = analyze(path)
        summary.append((label, tot, model))
        print(f"\n## {label}  ({model}, {tot['requests']} requests)")
        print(f"  totals: uncached_in={tot['inp']:,} cache_write={tot['cw']:,} cache_read={tot['cr']:,} output={tot['out']:,}  weighted_units={cost(tot):,.0f}")
        rows = sorted(by_cat.items(), key=lambda kv: -cost(kv[1]))
        T = sum(cost(c) for _, c in rows) or 1
        print(f"  {'category':45s} {'calls':>5s} {'ctx_added':>10s} {'ctx_reread':>11s} {'output':>8s} {'share':>6s}")
        for cat, c in rows:
            grand[cat].update(c)
            print(f"  {cat:45s} {int(c['calls']):5d} {c['cw']:10,.0f} {c['cr']:11,.0f} {c['out']:8,.0f} {100*cost(c)/T:5.1f}%")
    print("\n## ALL AGENTS")
    rows = sorted(grand.items(), key=lambda kv: -cost(kv[1]))
    T = sum(cost(c) for _, c in rows) or 1
    for cat, c in rows:
        print(f"  {cat:45s} {int(c['calls']):5d} {c['cw']:10,.0f} {c['cr']:11,.0f} {c['out']:8,.0f} {100*cost(c)/T:5.1f}%")
    print("\n## per-agent totals")
    for label, tot, model in summary:
        print(f"  {label:28s} req={tot['requests']:3d} in={tot['inp']+tot['cw']+tot['cr']:>10,} out={tot['out']:>7,} units={cost(tot):>9,.0f}  ${cost(tot)*PRICE_IN.get(model,0)/1e6:6.3f}")
