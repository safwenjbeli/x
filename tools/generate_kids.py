"""Generate the kids track (ages 5+): levels/levels_kids.json

Usage:  python3 tools/generate_kids.py [count]
Levels grow from 2 to 5 picture words on grids of at most 5x5 to 7x7.
Words come back across levels (there are about 100 picture words), least-used first.
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LANG = sys.argv[2] if len(sys.argv) > 2 else "ar"
if LANG == "ar":
    from kids_bank import WORDS
else:
    from kids_i18n import words
    WORDS = words(LANG)
EXTRA = 0 if LANG == "ar" else 2   # Latin-script words are longer
from xw import build, finalize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 40
random.seed(5)
PIC = {w: p for w, c, p in WORDS}
uses = {w: 0 for w, c, p in WORDS}
prev = set()
out = []
for L in range(1, COUNT + 1):
    target = 2 + round((L - 1) * 3 / (COUNT - 1))      # 2 -> 5 words
    maxsize = 5 + EXTRA + round((L - 1) * 2 / (COUNT - 1))     # 5x5 -> 7x7 (Latin: 7x7 -> 9x9)
    maxlen = (4 if L <= COUNT // 3 else 5 if L <= 2 * COUNT // 3 else 6) + EXTRA
    best = None
    for trial in range(200):
        cand = [(w, c) for w, c, p in WORDS if len(w) <= min(maxlen, maxsize) and w not in prev]
        random.shuffle(cand)
        cand.sort(key=lambda x: uses[x[0]])
        res = build(cand[:30], target, maxsize)
        if not res:
            continue
        grid, placed = res
        inter = sum(len(p[0]) for p in placed) - len(grid)
        key = (min(len(placed), target), -sum(uses[p[0]] for p in placed), inter)
        if best is None or key > best[0]:
            best = (key, grid, placed)
        if len(placed) >= target and trial > 40:
            break
    _, grid, placed = best
    placed = placed[:target] if len(placed) > target else placed
    rows, cols, g, words = finalize(grid, placed)
    runs = [s for row in g for s in row.split("#") if len(s) > 1]
    runs += [s for c in range(cols) for s in "".join(r[c] for r in g).split("#") if len(s) > 1]
    assert sorted(runs) == sorted(w["answer"] for w in words), L
    for p in placed:
        uses[p[0]] += 1
    prev = {p[0] for p in placed}
    out.append({"rows": rows, "cols": cols, "grid": g,
                "words": [dict(w, picture=PIC[w["answer"]]) for w in words]})

json.dump({"title": "للصغار", "levels": out}, open(os.path.join(ROOT, "levels", "levels_kids.json" if LANG == "ar" else f"levels_kids_{LANG}.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"{len(out)} kids levels; words per level: {[len(l['words']) for l in out]}; max grid {max(max(l['rows'], l['cols']) for l in out)}")
print(f"distinct words used: {sum(1 for v in uses.values() if v)} of {len(uses)}")
