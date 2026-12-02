"""Verifications des resultats du memoire (DM9). Usage: python3 verif_dm9.py"""
from common import bfs, breakpoints, flip
from collections import Counter

# 1) nombre de piles a exactement 2 breakpoints = (n-2)(5n-9)/2 ;
#    les (n-1)(n-2) piles de L2 ont toutes b = 2 ;
#    donc #{b=2, d>=3} = (n-2)(3n-7)/2
for n in range(3, 10):
    dist = bfs(n)
    b2 = [p for p in dist if breakpoints(p) == 2]
    assert len(b2) == (n - 2) * (5 * n - 9) // 2
    L2 = [p for p, d in dist.items() if d == 2]
    assert all(breakpoints(p) == 2 for p in L2)
    assert sum(1 for p in b2 if dist[p] >= 3) == (n - 2) * (3 * n - 7) // 2
    mx = max(dist[p] for p in b2)
    print(f"n={n}: #(b=2)={len(b2)}  #(b=2,d>=3)={sum(1 for p in b2 if dist[p]>=3)}  max d sur b=2 : {mx}")

# 2) contre-exemples a la conjecture 2 (n = 9)
dist = bfs(9)
bad = []
for p, d in dist.items():
    if d == 0: continue
    ok = False
    for k in range(2, 10):
        q = flip(p, k)
        if dist[q] == d - 1 and breakpoints(q) <= breakpoints(p):
            ok = True; break
    if not ok: bad.append(p)
print("n=9 : piles sans retournement optimal qui ne fait pas monter b :", len(bad))
for p in sorted(bad): print("   ", p, "b =", breakpoints(p), "d =", dist[p])
for n in range(3, 9):
    dd = bfs(n)
    cnt = 0
    for p, d in dd.items():
        if d == 0: continue
        if not any(dd[flip(p,k)] == d-1 and breakpoints(flip(p,k)) <= breakpoints(p) for k in range(2, n+1)):
            cnt += 1
    print(f"n={n}: exceptions a la conjecture 2 : {cnt}")
