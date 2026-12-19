import json, random, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
LANG = sys.argv[2] if len(sys.argv) > 2 else "ar"
TIERS = importlib.import_module("bank_" + LANG).TIERS

random.seed(7)
DIFF = {"ar": ["سهل جداً", "سهل", "متوسط", "ممتع", "تحدٍّ"], "fr": ["Très facile", "Facile", "Moyen", "Amusant", "Défi"], "en": ["Very easy", "Easy", "Medium", "Fun", "Challenge"], "pt": ["Muito fácil", "Fácil", "Médio", "Divertido", "Desafio"]}[LANG]
used = set()

def fits(grid, w, r, c, d):
    dr, dc = (0, 1) if d == "across" else (1, 0)
    pr, pc = r - dr, c - dc
    if (pr, pc) in grid: return -1
    er, ec = r + dr * len(w), c + dc * len(w)
    if (er, ec) in grid: return -1
    inter = 0
    for i, ch in enumerate(w):
        rr, cc = r + dr * i, c + dc * i
        g = grid.get((rr, cc))
        if g is not None:
            if g[0] != ch or g[1] == d: return -1
            inter += 1
        else:
            # perpendicular neighbours must be empty
            for s in (-1, 1):
                if (rr + dc * s, cc + dr * s) in grid: return -1
    return inter

def bbox(cells):
    rs = [p[0] for p in cells]; cs = [p[1] for p in cells]
    return min(rs), max(rs), min(cs), max(cs)

def build(pool, target, maxsize):
    pool = pool[:]
    if not pool: return None
    random.shuffle(pool)
    pool.sort(key=lambda x: -len(x[0]) * random.random() ** 0.5)
    grid, placed = {}, []
    w, clue = pool.pop(0)
    if len(w) > maxsize: return None
    for i, ch in enumerate(w): grid[(0, i)] = (ch, "across")
    placed.append((w, clue, 0, 0, "across"))
    progress = True
    while len(placed) < target and progress:
        progress = False
        best = None
        for idx, (w, clue) in enumerate(pool):
            for (pr, pc), (ch, pd) in list(grid.items()):
                for i, wc in enumerate(w):
                    if wc != ch: continue
                    d = "down" if pd == "across" else "across"
                    r, c = (pr - i, pc) if d == "down" else (pr, pc - i)
                    k = fits(grid, w, r, c, d)
                    if k < 1: continue
                    cells = list(grid) + [(r + (i2 if d == "down" else 0), c + (i2 if d == "across" else 0)) for i2 in range(len(w))]
                    r0, r1, c0, c1 = bbox(cells)
                    if r1 - r0 + 1 > maxsize or c1 - c0 + 1 > maxsize: continue
                    area = (r1 - r0 + 1) * (c1 - c0 + 1)
                    score = k * 10 - area * 0.05 + random.random()
                    if best is None or score > best[0]:
                        best = (score, idx, w, clue, r, c, d)
        if best:
            _, idx, w, clue, r, c, d = best
            pool.pop(idx)
            for i, ch in enumerate(w):
                rr, cc = (r + i, c) if d == "down" else (r, c + i)
                if (rr, cc) not in grid: grid[(rr, cc)] = (ch, d)
            placed.append((w, clue, r, c, d))
            progress = True
    return grid, placed

def finalize(grid, placed):
    r0, r1, c0, c1 = bbox(list(grid))
    rows, cols = r1 - r0 + 1, c1 - c0 + 1
    words = [dict(answer=w, clue=cl, row=r - r0, col=c - c0, direction=d) for w, cl, r, c, d in placed]
    starts = sorted({(x["row"], x["col"]) for x in words})
    num = {p: i + 1 for i, p in enumerate(starts)}
    for x in words: x["number"] = num[(x["row"], x["col"])]
    words.sort(key=lambda x: (x["direction"] != "across", x["number"]))
    g = [["#"] * cols for _ in range(rows)]
    for (r, c), (ch, _) in grid.items(): g[r - r0][c - c0] = ch
    return rows, cols, ["".join(row) for row in g], words

levels = []
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
for L in range(1, N + 1):
    t = (L - 1) // (N // 5)
    target = 3 + round((L - 1) * 7 / (N - 1))
    maxsize = 6 + round((L - 1) * 5 / (N - 1))
    cur = [x for x in TIERS[t] if x[0] not in used and len(x[0]) <= maxsize]
    prev = [x for tt in range(t - 1, -1, -1) for x in TIERS[tt] if x[0] not in used and len(x[0]) <= maxsize][:80] if t else []
    best = None
    for trial in range(400):
        pool = cur if (trial < 250 and len(cur) >= target*3) or not prev else cur + random.sample(prev, min(len(prev), 25))
        res = build(pool, target, maxsize)
        if not res: continue
        grid, placed = res
        ntier = sum(1 for p in placed if (p[0], p[1]) in TIERS[t])
        r0, r1, c0, c1 = bbox(list(grid))
        inter = sum(len(p[0]) for p in placed) - len(grid)
        key = (min(len(placed), target), ntier, inter, -(r1 - r0 + 1) * (c1 - c0 + 1))
        if best is None or key > best[0]: best = (key, grid, placed)
        if len(placed) >= target and ntier == len(placed) and trial > 60: break
    if best is None: print("FAIL", L, t, len(cur), len(prev), target, maxsize); raise SystemExit
    _, grid, placed = best
    for p in placed: used.add(p[0])
    rows, cols, g, words = finalize(grid, placed)
    levels.append(dict(level=L, difficulty=DIFF[t], rows=rows, cols=cols, grid=g, words=words))

# ---- validation: every run of 2+ letters must be exactly a listed answer
allans = []
for lv in levels:
    g = lv["grid"]; R, C = lv["rows"], lv["cols"]
    runs = []
    for r in range(R):
        for seg in g[r].split("#"):
            if len(seg) > 1: runs.append(seg)
    for c in range(C):
        col = "".join(g[r][c] for r in range(R))
        for seg in col.split("#"):
            if len(seg) > 1: runs.append(seg)
    ans = sorted(w["answer"] for w in lv["words"])
    assert sorted(runs) == ans, (lv["level"], sorted(runs), ans)
    for w in lv["words"]:
        for i, ch in enumerate(w["answer"]):
            r = w["row"] + (i if w["direction"] == "down" else 0)
            c = w["col"] + (i if w["direction"] == "across" else 0)
            assert g[r][c] == ch
    allans += ans
assert len(allans) == len(set(allans)), "duplicate answers"

json.dump({"title": "كلمات متقاطعة", "levels": levels}, open(os.path.join(ROOT, "levels", f"levels_{LANG}.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
for lv in levels:
    print(lv["level"], lv["difficulty"], f'{lv["rows"]}x{lv["cols"]}', len(lv["words"]))
