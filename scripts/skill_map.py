#!/usr/bin/env python3
"""Check docs/skill-map.json against the skills in this repo and write the map into README.md.

  python3 scripts/skill_map.py           check, then update the README block
  python3 scripts/skill_map.py --check   check only; exit 1 on a bad map or a stale README

Rules: every node is public and has a skills/<id>/ folder, every folder is on the map, and every
link that is not a plain chain step is really mentioned in one of the two skills. Stdlib only.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- skill-map:start -->", "<!-- skill-map:end -->"
NODE_KEYS = {"id", "name", "type", "group", "summary", "summary_tr", "visibility"}
EDGE_KEYS = {"from", "to", "kind", "carries", "carries_tr"}
KINDS = {"chain", "uses", "brand", "learns"}


def skill_text(root, sid):
    return "\n".join(p.read_text(encoding="utf-8", errors="ignore")
                     for p in sorted((root / "skills" / sid).rglob("*")) if p.suffix in {".md", ".py"})


def mentions(text, sid):
    return re.search(rf"(?<![\w-]){re.escape(sid)}(?![\w-])", text) is not None


def problems(data, root=ROOT):
    out = []
    ids = [n.get("id") for n in data["nodes"]]
    folders = {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
    for n in data["nodes"]:
        if n.get("visibility") != "public":
            out.append(f"{n.get('id')}: only public skills belong in this file")
        if set(n) - NODE_KEYS:
            out.append(f"{n.get('id')}: field not allowed here: {sorted(set(n) - NODE_KEYS)}")
    if len(ids) != len(set(ids)):
        out.append("duplicate node id")
    out += [f"{i}: on the map but skills/{i}/ is missing" for i in ids if i not in folders]
    out += [f"{f}: in skills/ but not on the map" for f in sorted(folders - set(ids))]
    for e in data["edges"]:
        a, b, tag = e.get("from"), e.get("to"), f"{e.get('from')} -> {e.get('to')}"
        if set(e) - EDGE_KEYS or e.get("kind") not in KINDS:
            out.append(f"{tag}: unknown field or kind")
        if a not in folders or b not in folders or a not in ids or b not in ids:
            out.append(f"{tag}: unknown skill")
            continue
        ta, tb = skill_text(root, a), skill_text(root, b)
        if e["kind"] == "brand":
            ok = re.search(r"brand[ -]kit|brands/", tb, re.I)
        elif e["kind"] == "chain":
            ok = "CF-PIECE-CONTRACT" in ta or "CF-PIECE-CONTRACT" in tb
        else:
            ok = mentions(ta, b) or mentions(tb, a)
        if not ok:
            out.append(f"{tag}: neither skill mentions the other")
    return out


def block(data):
    name = {n["id"]: n["name"] for n in data["nodes"]}
    key = {i: "n" + re.sub(r"\W", "_", i) for i in name}
    arrow = {"chain": "==>", "uses": "-->", "brand": "-.->", "learns": "-.->"}
    lines = ["```mermaid", "flowchart TB"]
    # no group boxes: GitHub failed to draw this map with an arrow into a box, so node shape tells the groups apart
    first = data["groups"][0]["id"]
    for n in data["nodes"]:
        left, right = ("([", "])") if n["group"] == first else ("[", "]")
        lines.append(f'  {key[n["id"]]}{left}"{n["name"]}"{right}')
    # only the first brand-kit.md arrow into the factory is drawn, to keep it readable; the table has every link
    group = {n["id"]: n["group"] for n in data["nodes"]}
    brand_drawn = False
    for e in data["edges"]:
        if e["kind"] == "brand" and group[e["to"]] != group[e["from"]]:
            if brand_drawn:
                continue
            brand_drawn = True
        lines.append(f'  {key[e["from"]]} {arrow[e["kind"]]} {key[e["to"]]}')
    lines += ["```", "", "Round = works alone · square = Content Factory step · thick = the factory order · thin = one skill uses "
              "another · dotted = `brand-kit.md` (later steps read it too, see the table) and results coming back to `/formula`.", "",
              "<details><summary>Every connection as a table</summary>", "", "| From | Hands over | To |", "|---|---|---|"]
    lines += [f'| `{name[e["from"]]}` | {e["carries"]} | `{name[e["to"]]}` |' for e in data["edges"]]
    lines += ["", "</details>"]
    return "\n".join(lines)


def render(readme, data):
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise SystemExit("README.md needs exactly one skill-map start and end marker")
    head, rest = readme.split(START)
    return f"{head}{START}\n{block(data)}\n{END}{rest.split(END)[1]}"


def main(argv):
    data = json.loads((ROOT / "docs/skill-map.json").read_text(encoding="utf-8"))
    bad = problems(data)
    for b in bad:
        print("skill-map:", b)
    if bad:
        return 1
    path = ROOT / "README.md"
    old = path.read_text(encoding="utf-8")
    new = render(old, data)
    if "--check" in argv:
        if new != old:
            print("skill-map: README.md is stale, run python3 scripts/skill_map.py")
            return 1
    elif new != old:
        path.write_text(new, encoding="utf-8")
    print(f"skill-map: OK, {len(data['nodes'])} skills, {len(data['edges'])} links")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
