#!/usr/bin/env python3
"""Regenerate editor/index.html from editor/index.template.html plus the
canonical <tail>.json files at the repo root.

The editor is a single self-contained file: the checklist data is embedded
so it works from file://, GitHub Pages, or anywhere else with no server.
After editing <tail>.json by hand, re-run this script so the embedded
copy stays in sync with the canonical JSON.

Usage: python3 tools/embed.py   (run from the repo root)
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TAILS = ["N949KC", "N6189Q", "N21200"]

data = {}
for tail in TAILS:
    data[tail] = json.loads((ROOT / f"{tail}.json").read_text())

tpl = (ROOT / "editor" / "index.template.html").read_text()
assert "/*__EMBEDDED_DATA__*/" in tpl, "placeholder missing from template"
embedded = "const EMBEDDED = " + json.dumps(data, separators=(",", ":"), ensure_ascii=False) + ";"
out = tpl.replace("/*__EMBEDDED_DATA__*/", embedded)
(ROOT / "editor" / "index.html").write_text(out)
print(f"wrote editor/index.html ({len(out)} bytes)")
