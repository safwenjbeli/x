"""Generate the daily puzzles: www/daily.json (365 puzzles, one per day, then it repeats).

Usage:  python3 tools/generate_daily.py [count]
Each daily puzzle has 6 words on a grid of at most 8x8, mixing all tiers.
A word is not reused within 40 days.
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
LANG = sys.argv[2] if len(sys.argv) > 2 else "ar"
TIERS = importlib.import_module("bank_" + LANG).TIERS
from xw import build, finalize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 365
random.seed(2026)
ALL = [(w, c, t) for t, tier in enumerate(TIERS) for w, c in tier]
recent = []  # words used in the last 40 days
out = []
for day in range(COUNT):
    block = set(w for d in recent[-40:] for w in d)
    pool = [(w, c) for w, c, t in ALL if w not in block and len(w) <= 8]
    best = None
    for trial in range(120):
        sample = random.sample(pool, 60)
        res = build(sample, 6, 8)
        if not res:
            continue
        grid, placed = res
        inter = sum(len(p[0]) for p in placed) - len(grid)
        key = (len(placed), inter)
        if best is None or key > best[0]:
            best = (key, grid, placed)
        if len(placed) >= 6 and trial > 20:
            break
    _, grid, placed = best
    rows, cols, g, words = finalize(grid, placed)
    # validation: every run of 2+ letters is exactly one answer
    runs = [seg for row in g for seg in row.split("#") if len(seg) > 1]
    runs += [seg for c in range(cols) for seg in "".join(r[c] for r in g).split("#") if len(seg) > 1]
    assert sorted(runs) == sorted(w["answer"] for w in words), day
    recent.append([p[0] for p in placed])
    out.append({"r": rows, "c": cols,
                "w": [[w["number"], w["direction"][0], w["row"], w["col"], w["answer"], w["clue"]] for w in words]})

path = os.path.join(ROOT, "www", "daily.json" if LANG == "ar" else f"daily-{LANG}.json")
json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"{len(out)} daily puzzles, word counts: min {min(len(d['w']) for d in out)}, "
      f"max grid {max(max(d['r'], d['c']) for d in out)} -> {path} ({os.path.getsize(path)//1024} KB)")
