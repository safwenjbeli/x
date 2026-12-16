"""Build www/index.html from tools/app_template.html + levels/levels_ar.json.

Usage:  python3 tools/build.py
Run it after editing the template or regenerating the levels.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tpl = open(os.path.join(ROOT, "tools", "app_template.html"), encoding="utf-8").read()
levels = json.load(open(os.path.join(ROOT, "levels", "levels_ar.json"), encoding="utf-8"))["levels"]

if len(levels) % 5:
    raise SystemExit("The number of levels must be a multiple of 5 (one fifth per difficulty tier).")

data = [{"r": l["rows"], "c": l["cols"],
         "w": [[w["number"], w["direction"][0], w["row"], w["col"], w["answer"], w["clue"]] for w in l["words"]]}
        for l in levels]
js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
kids = json.load(open(os.path.join(ROOT, "levels", "levels_kids.json"), encoding="utf-8"))["levels"]
kd = [{"r": l["rows"], "c": l["cols"],
       "w": [[w["number"], w["direction"][0], w["row"], w["col"], w["answer"], w["clue"], w["picture"]] for w in l["words"]]}
      for l in kids]
logo = open(os.path.join(ROOT, "www", "logo.svg"), encoding="utf-8").read().replace('id="g"', 'id="lg"').replace("url(#g)", "url(#lg)")
html = tpl.replace("__LOGO__", logo).replace("__DATA__", js).replace("__KIDS__", json.dumps(kd, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
n = len(levels)
html = re.sub(r"\b100 مرحلة", f"{n} مرحلة", html)
html = html.replace("0/100</b>", f"0/{n}</b>").replace("0/300</b>", f"0/{n*3}</b>")
open(os.path.join(ROOT, "www", "index.html"), "w", encoding="utf-8").write(html)

# bump the offline cache so installed apps pick up the new build
sw_path = os.path.join(ROOT, "www", "sw.js")
sw = open(sw_path, encoding="utf-8").read()
sw = re.sub(r'const CACHE = "kalimat-v(\d+)"', lambda m: f'const CACHE = "kalimat-v{int(m.group(1)) + 1}"', sw)
open(sw_path, "w", encoding="utf-8").write(sw)
print(f"Built www/index.html with {n} levels ({len(html)//1024} KB)")
