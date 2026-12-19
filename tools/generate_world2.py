"""Append "World 2" levels after the existing ones in levels/levels_<lang>.json.
Existing levels are never changed (players' progress is stored by level number).
Usage: python3 tools/generate_world2.py <count> <lang>
World 2 grids are a little bigger (4 -> 11 words, up to 12x12). A word can come back,
but never within 30 levels of its last use, and never twice in the same grid.
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
M = int(sys.argv[1]); LANG = sys.argv[2]
src = open(os.path.join(HERE, "generate_levels.py"), encoding="utf-8").read()
head = src[:src.index("levels = []\n")]
sys.argv = [sys.argv[0], "100", LANG]
g = {"__file__": os.path.join(HERE, "generate_levels.py")}; exec(head, g)
TIERS, build, bbox, finalize = g["TIERS"], g["build"], g["bbox"], g["finalize"]
NAMES = {"pt": ["Mundo 2 · Fácil", "Mundo 2 · Médio", "Mundo 2 · Difícil", "Mundo 2 · Expert", "Mundo 2 · Mestre"],
         "fr": ["Monde 2 · Facile", "Monde 2 · Moyen", "Monde 2 · Difficile", "Monde 2 · Expert", "Monde 2 · Maître"],
         "en": ["World 2 · Easy", "World 2 · Medium", "World 2 · Hard", "World 2 · Expert", "World 2 · Master"],
         "ar": ["العالم 2 · سهل", "العالم 2 · متوسط", "العالم 2 · صعب", "العالم 2 · خبير", "العالم 2 · أستاذ"]}[LANG]
path = os.path.join(ROOT, "levels", f"levels_{LANG}.json")
data = json.load(open(path, encoding="utf-8"))
old = [l for l in data["levels"] if l.get("world", 1) != 2]; N0 = len(old)
random.seed(2026)
last = {}
for w in old[-30:]:
    for x in w["words"]: last[x["answer"]] = -1
new = []
for i in range(M):
    t = i // (M // 5)
    target = 4 + round(i * 7 / (M - 1)); maxsize = 7 + round(i * 5 / (M - 1))
    ok = lambda x: len(x[0]) <= maxsize and (x[0] not in last or i - last[x[0]] > 30)
    # world 2 draws from one tier higher than world 1 did at the same position, so it starts harder
    tt = min(4, t + 1) if i % (M // 5) >= (M // 10) else t
    cur = [x for x in TIERS[tt] if ok(x)]
    more = [x for k in range(5) if k != tt for x in TIERS[k] if ok(x)]
    best = None
    for trial in range(400):
        pool = cur if (trial < 200 and len(cur) >= target * 3) else cur + random.sample(more, min(len(more), 40))
        res = build(pool, target, maxsize)
        if not res: continue
        grid, placed = res
        r0, r1, c0, c1 = bbox(list(grid))
        inter = sum(len(p[0]) for p in placed) - len(grid)
        key = (min(len(placed), target), inter, -(r1 - r0 + 1) * (c1 - c0 + 1))
        if best is None or key > best[0]: best = (key, grid, placed)
        if len(placed) >= target and trial > 40: break
    _, grid, placed = best
    if len(placed) < target - 1: raise SystemExit(f"FAIL {LANG} world2 #{i+1}: {len(placed)}/{target}")
    for p in placed: last[p[0]] = i
    rows, cols, gr, words = finalize(grid, placed)
    new.append(dict(level=N0 + i + 1, world=2, difficulty=NAMES[t], rows=rows, cols=cols, grid=gr, words=words))
# validation (same rules as world 1)
for lv in new:
    gg = lv["grid"]; R, C = lv["rows"], lv["cols"]; runs = []
    for r in range(R): runs += [s for s in gg[r].split("#") if len(s) > 1]
    for c in range(C): runs += [s for s in "".join(gg[r][c] for r in range(R)).split("#") if len(s) > 1]
    ans = sorted(w["answer"] for w in lv["words"])
    assert sorted(runs) == ans, (lv["level"], runs, ans)
    assert len(set(ans)) == len(ans)
data["levels"] = old + new
json.dump(data, open(path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
import statistics
print(LANG, "world1", N0, "+ world2", len(new), "| words/level", min(len(l["words"]) for l in new), "-", max(len(l["words"]) for l in new),
      "| max grid", max(max(l["rows"], l["cols"]) for l in new), "| distinct words", len({w["answer"] for l in new for w in l["words"]}))
