"""Distribution des distances, ecart g = d - b, et verifications (DM9)."""
import json, sys
from collections import Counter
from common import bfs, breakpoints



out = {}
for n in range(2, int(sys.argv[1]) + 1):
    dist = bfs(n)
    levels = Counter(dist.values())
    gaps = Counter(d - breakpoints(p) for p, d in dist.items())
    bcount = Counter(breakpoints(p) for p in dist)
    out[n] = {"levels": [levels[k] for k in range(max(levels) + 1)],
              "gaps": [gaps[k] for k in range(max(gaps) + 1)],
              "bcount": [bcount[k] for k in range(max(bcount) + 1)]}
    print(n, out[n], flush=True)
json.dump(out, open("data_unburnt.json", "w"))
