#!/usr/bin/env python3
"""trace.py — check that IDs agree across one feature's artifacts (L3).

    python3 scripts/trace.py DIR [--ready] [--done T-1,T-2] [--mermaid]
    → FILE:LINE: RULE message        exit 0 clean · 1 findings · 2 usage

  T-SERVES      a story or task table has no Serves column, or a row's Serves is empty
  T-RESOLVE     a Serves cell names a REQ-n or US-n that no artifact in DIR defines
  T-ORPHAN      a requirement no story serves, or a story no task serves
  T-DEP-UNKNOWN a DEP-n is used that the program roadmap does not define
  T-DEP-CLASH   a DEP-n row elsewhere shares almost no words with the roadmap's row
  T-CYCLE       task or story dependencies form a loop

--ready lists the tasks whose dependencies are all done: the ones you name with --done and
any row whose own Status cell says done. It estimates and orders nothing. A rule runs only
when DIR holds both sides of it (no PRD, no requirement checks). Read-only. DEP-CLASH
compares words, so a heavily reworded copy can be flagged; read the two rows.
"""

import argparse
import re
import sys
from pathlib import Path

ID = re.compile(r"\b(REQ|US|DEP|T)-\d+\b")
DEFINES = re.compile(r"^\s*(?:[-*]\s+)?(?:\*\*)?(REQ-\d+)(?:\*\*)?(?:\s*[:—-]|\s)")


def _cells(line: str) -> list:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(text: str):
    """(header cells in lower case, [(line number, cells)]) for each Markdown table."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"\|?[\s:|-]+$", lines[i + 1]):
            header = [h.replace("*", "").lower() for h in _cells(lines[i])]
            j, rows = i + 2, []
            while j < len(lines) and lines[j].startswith("|"):
                rows.append((j + 1, _cells(lines[j])))
                j += 1
            yield header, rows
            i = j
        else:
            i += 1


def _words(text: str) -> set:
    return {w for w in re.findall(r"[a-z]{4,}", text.lower())}


def read(directory: Path) -> dict:
    d = {"req": {}, "us": {}, "task": {}, "roadmap": {}, "dep_rows": [], "dep_uses": [], "no_serves": []}
    for path in sorted(directory.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = next((l for l in text.splitlines() if l.startswith("# ")), "").lower()
        for n, line in enumerate(text.splitlines(), start=1):
            where = (path.name, n)
            m = DEFINES.match(line)
            if m:
                d["req"].setdefault(m.group(1), where)
            if not line.startswith(">"):
                d["dep_uses"] += [(x, where) for x in re.findall(r"\bDEP-\d+\b", line)]
        for header, rows in tables(text):
            if not header or header[0] not in ("id", "#"):
                continue
            cell = lambda row, name: row[header.index(name)] if name in header and header.index(name) < len(row) else ""
            for n, row in rows:
                key = row[0].replace("*", "")
                where = (path.name, n)
                if re.fullmatch(r"REQ-\d+", key):
                    d["req"].setdefault(key, where)
                kind = "us" if re.fullmatch(r"US-\d+", key) and "summary" in header else (
                    "task" if re.fullmatch(r"T-\d+", key) and "task" in header else None)
                if kind:
                    if "serves" not in header:
                        d["no_serves"].append((key, where, "table has no Serves column"))
                    elif not cell(row, "serves").strip("—- "):
                        d["no_serves"].append((key, where, "Serves is empty"))
                    deps = cell(row, "depends on") or cell(row, "dependencies")
                    d[kind].setdefault(key, {"at": where, "serves": cell(row, "serves"),
                                             "deps": deps, "status": cell(row, "status")})
                if re.fullmatch(r"DEP-\d+", key) and len(row) > 1:
                    if "slack" in header or title.startswith("# program roadmap"):
                        d["roadmap"].setdefault(key, row[1])
                    else:
                        d["dep_rows"].append((key, where, row[1]))
    return d


def check(d: dict) -> list:
    out = [(w, "T-SERVES", f"{k}: {why}") for k, w, why in d["no_serves"]]
    defined = {"REQ": d["req"], "US": d["us"]}
    for item in list(d["us"].items()) + list(d["task"].items()):
        key, row = item
        for m in ID.finditer(row["serves"]):
            have = defined.get(m.group(1))
            if have and m.group(0) not in have:
                out.append((row["at"], "T-RESOLVE", f"{key} serves {m.group(0)}, which nothing here defines"))
    served_by_stories = " ".join(r["serves"] for r in d["us"].values())
    if any(r["serves"] for r in d["us"].values()):
        for req, where in d["req"].items():
            if not re.search(rf"\b{req}(?!\d)", served_by_stories):
                out.append((where, "T-ORPHAN", f"no story serves {req}"))
    task_serves = " ".join(r["serves"] for r in d["task"].values())
    if re.search(r"\b(US|REQ)-\d", task_serves):
        for us, row in d["us"].items():
            reqs = re.findall(r"\bREQ-\d+", row["serves"])
            if not any(re.search(rf"\b{x}(?!\d)", task_serves) for x in [us] + reqs):
                out.append((row["at"], "T-ORPHAN", f"no task serves {us} or its requirement"))
    if d["roadmap"]:
        seen = set()
        for dep, where in d["dep_uses"]:
            if dep not in d["roadmap"] and (dep, where[0]) not in seen:
                seen.add((dep, where[0]))
                out.append((where, "T-DEP-UNKNOWN", f"{dep} is not in the program roadmap"))
        for dep, where, what in d["dep_rows"]:
            ours, theirs = _words(what), _words(d["roadmap"].get(dep, ""))
            if ours and theirs and len(ours & theirs) / len(ours | theirs) < 0.15:
                out.append((where, "T-DEP-CLASH", f"{dep} here is '{what}', in the roadmap '{d['roadmap'][dep]}'"))
    return out + cycles(d)


def cycles(d: dict) -> list:
    graph = {k: [m.group(0) for m in ID.finditer(r["deps"])] for kind in ("task", "us") for k, r in d[kind].items()}
    where = {k: r["at"] for kind in ("task", "us") for k, r in d[kind].items()}
    out, done = [], set()

    def visit(node, path):
        if node in path:
            out.append((where[node], "T-CYCLE", " -> ".join(path[path.index(node):] + [node])))
            return
        if node in done or node not in graph:
            return
        for dep in graph[node]:
            visit(dep, path + [node])
        done.add(node)

    for k in graph:
        visit(k, [])
    return out


def ready(d: dict, done: set) -> list:
    done = done | {k for k, r in d["task"].items() if r["status"].strip().lower() == "done"}
    return [k for k, r in d["task"].items() if k not in done
            and all(m.group(0) in done for m in ID.finditer(r["deps"]))
            and "CONFIRM" not in r["deps"]]


def mermaid(d: dict) -> str:
    """A Mermaid flowchart of requirement -> story -> task and task dependencies."""
    edges = []
    for kind in ("us", "task"):
        for key, row in d[kind].items():
            edges += [(m.group(0), key) for m in ID.finditer(row["serves"]) if m.group(1) in ("REQ", "US")]
            edges += [(m.group(0), key) for m in ID.finditer(row["deps"])]
    node = lambda x: f'{x.replace("-", "_")}["{x}"]'
    return "\n".join(["flowchart LR"] + [f"  {node(a)} --> {node(b)}" for a, b in sorted(set(edges))])


def longest_chain(d: dict) -> list:
    """The longest dependency chain among tasks and stories, counted in links; no durations."""
    graph = {k: [m.group(0) for m in ID.finditer(r["deps"])] for kind in ("task", "us") for k, r in d[kind].items()}

    def walk(node, seen):
        best = []
        for dep in graph.get(node, []):
            if dep not in seen:
                chain = walk(dep, seen | {dep})
                best = chain if len(chain) > len(best) else best
        return best + [node]

    return max((walk(k, {k}) for k in graph), key=len, default=[])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("directory")
    ap.add_argument("--ready", action="store_true", help="list tasks whose dependencies are done")
    ap.add_argument("--mermaid", action="store_true", help="print a Mermaid diagram of the IDs")
    ap.add_argument("--done", default="", help="comma-separated IDs already done")
    a = ap.parse_args(argv)
    root = Path(a.directory)
    if not root.is_dir() or not list(root.rglob("*.md")):
        print(f"trace: no Markdown artifacts in {root}", file=sys.stderr)
        return 2
    d = read(root)
    findings = check(d)
    for (name, line), rule, msg in findings:
        print(f"{name}:{line}: {rule} {msg}")
    print(f"trace: {len(d['req'])} requirement(s), {len(d['us'])} story(ies), {len(d['task'])} task(s), "
          f"{len(findings)} finding(s)")
    if a.ready:
        print("ready: " + (", ".join(ready(d, {x.strip() for x in a.done.split(",") if x.strip()})) or "none"))
    if a.mermaid:
        print("longest chain: " + (" -> ".join(longest_chain(d)) or "none"))
        print(f"```mermaid\n{mermaid(d)}\n```")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
