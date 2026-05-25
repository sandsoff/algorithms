import random
import time
import sys
import matplotlib.pyplot as plt
import numpy as np

sys.setrecursionlimit(500000)

c = 0
m = 0
d = 0

def qs(a, lo, hi, dep=0):
    global c, m, d
    if dep > d:
        d = dep
    if lo >= hi:
        return
    p = a[(lo + hi) // 2]
    i, j = lo - 1, hi + 1
    while True:
        i += 1
        while a[i] < p:
            c += 1
            i += 1
        c += 1
        j -= 1
        while a[j] > p:
            c += 1
            j -= 1
        c += 1
        if i >= j:
            break
        a[i], a[j] = a[j], a[i]
        m += 3
    qs(a, lo, j, dep + 1)
    qs(a, j + 1, hi, dep + 1)

def reset():
    global c, m, d
    c = 0; m = 0; d = 0

def run(arr):
    reset()
    a = arr.copy()
    t = time.perf_counter()
    qs(a, 0, len(a) - 1)
    t = (time.perf_counter() - t) * 1000
    return c, m, c + m, t, d

print("Enter 5 numbers separated by space:")
inp = list(map(int, input().replace(',', ' ').split()))[:5]
rc, rm, rcm, rt, rd = run(inp)
print("Result:", sorted(inp))
print(f"C={rc} M={rm} depth={rd}")

sizes = [10000, 100000, 200000, 400000, 600000]

def rnd(n): return [random.randint(1, 10**6) for _ in range(n)]
def srt(n): return list(range(1, n+1))

cases = [("Average", rnd), ("Best", rnd), ("Worst", srt)]
res = {}

for name, gen in cases.items() if hasattr(cases, 'items') else cases:
    print(f"\n{name}")
    print(f"{'n':>10} {'C':>14} {'M':>14} {'C+M':>14} {'T ms':>10} {'depth':>8}")
    print("-" * 60)
    rows = []
    for n in sizes:
        rc, rm, rcm, rt, rd = run(gen(n))
        rows.append((n, rc, rm, rcm, rt, rd))
        print(f"{n:>10} {rc:>14} {rm:>14} {rcm:>14} {rt:>10.2f} {rd:>8}")
    res[name] = rows

fig, ax = plt.subplots(figsize=(10, 5))
for name, rows in res.items():
    ax.plot([r[0] for r in rows], [r[4] for r in rows], marker="o", label=name)
ax.set_xlabel("n"); ax.set_ylabel("T, ms")
ax.set_title("T(n)"); ax.legend(); ax.grid(True)
fig.tight_layout()
fig.savefig("graph_time.png", dpi=150)

fig2, axes = plt.subplots(1, 3, figsize=(18, 5))
for ax, (name, rows) in zip(axes, res.items()):
    ns = np.array([r[0] for r in rows])
    cm = np.array([r[3] for r in rows])
    fa = ns * np.log2(ns)
    ax.plot(ns, fa / fa[-1], "b--", marker="s", label="n·log2n")
    ax.plot(ns, cm / cm[-1], "r-", marker="o", label="C+M")
    ax.set_title(name); ax.legend(); ax.grid(True)
fig2.suptitle("Theory vs Empirical Complexity")
fig2.tight_layout()
fig2.savefig("graph_complexity.png", dpi=150)

print("\nDone")
