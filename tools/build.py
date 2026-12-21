"""Build www/index.html from tools/app_template.html, tools/strings.js and the levels in levels/.

Languages: ar (levels_ar.json, levels_kids.json, www/daily.json),
           fr / en (levels_<lang>.json, levels_kids_<lang>.json, www/daily-<lang>.json).
Usage:  python3 tools/build.py
Run it after editing the template, the texts or the levels.
"""
import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LV = os.path.join(ROOT, "levels")
tpl = open(os.path.join(ROOT, "tools", "app_template.html"), encoding="utf-8").read()
strings = open(os.path.join(ROOT, "tools", "strings.js"), encoding="utf-8").read().strip()

def compact(levels, kids=False):
    return [{"r": l["rows"], "c": l["cols"],
             "w": [[w["number"], w["direction"][0], w["row"], w["col"], w["answer"], w["clue"]] + ([w["picture"]] if kids else [])
                   for w in l["words"]]} for l in levels]

langdata, counts = {}, {}
for lang in ("pt", "ar", "fr", "en"):
    lv = json.load(open(os.path.join(LV, f"levels_{lang}.json"), encoding="utf-8"))["levels"]
    kd = json.load(open(os.path.join(LV, "levels_kids.json" if lang == "ar" else f"levels_kids_{lang}.json"), encoding="utf-8"))["levels"]
    if len(lv) % 10:
        raise SystemExit(f"{lang}: the number of levels must be a multiple of 10 (one tenth per difficulty tier).")
    daily = "daily.json" if lang == "ar" else f"daily-{lang}.json"
    if not os.path.exists(os.path.join(ROOT, "www", daily)):
        raise SystemExit(f"{lang}: www/{daily} is missing (run tools/generate_daily.py 365 {lang}).")
    langdata[lang] = {"levels": compact(lv), "kids": compact(kd, True), "daily": daily}
    # proper spelling (with accents) of kids words, for the "find the letter" game
    if lang != "ar":
        import kids_i18n
        if lang == "pt":
            from kids_pt import ROWS as _R
            pairs = [l.split("|")[1].strip() for l in _R.strip().splitlines()]
        else:
            pairs = [l.split("|")[1 if lang == "fr" else 3].strip() for l in kids_i18n.ROWS.strip().splitlines()]
        langdata[lang]["spell"] = {kids_i18n.norm(w): w.upper() for w in pairs if kids_i18n.norm(w) != w.upper()}
    counts[lang] = (len(lv), len(kd))

js = json.dumps(langdata, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
logo = open(os.path.join(ROOT, "www", "logo.svg"), encoding="utf-8").read().replace('id="g"', 'id="lg"').replace("url(#g)", "url(#lg)")
html = tpl.replace("__LOGO__", logo).replace("__LANGDATA__", js).replace("__STRINGS__", strings)
open(os.path.join(ROOT, "www", "index.html"), "w", encoding="utf-8").write(html)

# bump the offline cache so installed apps pick up the new build
sw_path = os.path.join(ROOT, "www", "sw.js")
sw = open(sw_path, encoding="utf-8").read()
sw = re.sub(r'const CACHE = "kalimat-v(\d+)"', lambda m: f'const CACHE = "kalimat-v{int(m.group(1)) + 1}"', sw)
if '"daily-fr.json"' not in sw:
    sw = sw.replace('"daily.json",', '"daily.json", "daily-fr.json", "daily-en.json",')
if '"daily-pt.json"' not in sw:
    sw = sw.replace('"daily.json",', '"daily.json", "daily-pt.json",')
open(sw_path, "w", encoding="utf-8").write(sw)
print("Built www/index.html (%d KB): " % (len(html) // 1024) + ", ".join(f"{k} {a} levels + {b} kids" for k, (a, b) in counts.items()))
