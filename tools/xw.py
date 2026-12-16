"""Shared crossword layout helpers (used by generate_daily.py)."""
import json, random, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

DIFF = ["سهل جداً", "سهل", "متوسط", "ممتع", "تحدٍّ"]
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

