"""Append kids levels after the existing ones (existing levels never change).
Usage: python3 tools/generate_kids_more.py <count> <lang>
New levels go from 3 to 6 picture words, grids up to 8x8 (Latin: 10x10). Least-used words first.
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COUNT = int(sys.argv[1]); LANG = sys.argv[2]
if LANG == "ar":
    from kids_bank import WORDS
else:
    from kids_i18n import words
    WORDS = words(LANG)
EXTRA = 0 if LANG == "ar" else 2
from xw import build, finalize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, "levels", "levels_kids.json" if LANG == "ar" else f"levels_kids_{LANG}.json")
data = json.load(open(path, encoding="utf-8"))
old = data["levels"][:40]
random.seed(55)
PIC = {w: p for w, c, p in WORDS}
uses = {w: 0 for w, c, p in WORDS}
for l in old:
    for x in l["words"]:
        if x["answer"] in uses: uses[x["answer"]] += 1
prev = {x["answer"] for x in old[-1]["words"]}
out = []
for i in range(COUNT):
    target = 3 + round(i * 3 / (COUNT - 1))
    maxsize = 6 + EXTRA + round(i * 2 / (COUNT - 1))
    maxlen = (5 if i < COUNT // 2 else 7) + EXTRA
    best = None
    for trial in range(250):
        cand = [(w, c) for w, c, p in WORDS if len(w) <= min(maxlen, maxsize) and w not in prev]
        random.shuffle(cand); cand.sort(key=lambda x: uses[x[0]])
        res = build(cand[:34], target, maxsize)
        if not res: continue
        grid, placed = res
        inter = sum(len(p[0]) for p in placed) - len(grid)
        key = (min(len(placed), target), -sum(uses[p[0]] for p in placed), inter)
        if best is None or key > best[0]: best = (key, grid, placed)
        if len(placed) >= target and trial > 40: break
    _, grid, placed = best
    rows, cols, g, wds = finalize(grid, placed)
    runs = [s for row in g for s in row.split("#") if len(s) > 1]
    runs += [s for c in range(cols) for s in "".join(r[c] for r in g).split("#") if len(s) > 1]
    assert sorted(runs) == sorted(w["answer"] for w in wds), i
    for p in placed: uses[p[0]] += 1
    prev = {p[0] for p in placed}
    out.append({"rows": rows, "cols": cols, "grid": g, "words": [dict(w, picture=PIC[w["answer"]]) for w in wds]})
data["levels"] = old + out
json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(LANG, "kids:", len(data["levels"]), "| new words/level", [len(l["words"]) for l in out][::5], "| max grid", max(max(l["rows"], l["cols"]) for l in out))
