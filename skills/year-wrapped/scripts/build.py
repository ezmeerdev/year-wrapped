#!/usr/bin/env python3
"""Usage: build.py data.json out.html"""
import html, json, pathlib, sys

data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
if not data.get("cards"):
    sys.exit("data.json needs a non-empty 'cards' list")
for n, c in enumerate(data["cards"], 1):
    if not c.get("kicker") or not c.get("headline"):
        sys.exit(f"card {n} needs 'kicker' and 'headline'")
page = (pathlib.Path(__file__).parent.parent / "assets/template.html").read_text(encoding="utf-8")
page = page.replace("__TITLE__", html.escape(data.get("title", "My Wrapped")))
page = page.replace("__DATA__", json.dumps(data).replace("<", "\\u003c"))
pathlib.Path(sys.argv[2]).write_text(page, encoding="utf-8")
