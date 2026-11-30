#!/usr/bin/env python3
"""Minify tools/home.css and inline it into site/index.html (<style id="home-css">). Run after editing tools/home.css."""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
css = (root / "tools/home.css").read_text()
css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
css = re.sub(r"\s*\n\s*", "", css)
idx = root / "site/index.html"
html = idx.read_text()
new = re.sub(r'<style id="home-css">.*?</style>', lambda m: f'<style id="home-css">{css}</style>', html, flags=re.S)
idx.write_text(new)
print("inlined", len(css), "bytes")
