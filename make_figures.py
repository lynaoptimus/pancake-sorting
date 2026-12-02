"""Genere les figures du memoire (DM9) dans ../figures"""
import json, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import flip, bfs, breakpoints

plt.rcParams.update({"font.size": 10, "figure.dpi": 150})
D = json.load(open("data_unburnt.json"))
OUT = "../figures/"

# ---------- Fig : pancake graphs P3 and P4 ----------
def hexagon_order(start):
    """vertices of the 6-cycle (f3 f2)^3 contenant start"""
    order = [start]; cur = start
    for i in range(5):
        cur = flip(cur, 2 if i % 2 == 0 else 3) if True else cur
        order.append(cur)
    return order

def draw_pancake_graph(ax, n):
    import itertools
    verts = list(itertools.permutations(range(1, n + 1)))
    pos = {}
    if n == 3:
        order = hexagon_order((1, 2, 3))
        for i, v in enumerate(order):
            a = math.pi / 2 - 2 * math.pi * i / 6
            pos[v] = (math.cos(a), math.sin(a))
    else:
        import networkx as nx
        G = nx.Graph()
        for v in verts:
            for k in range(2, n + 1):
                G.add_edge(v, flip(v, k))
        # start from hexagon layout of each suffix group, then relax
        init = {}
        centers = {1: (-1.6, 1.6), 2: (1.6, 1.6), 3: (1.6, -1.6), 4: (-1.6, -1.6)}
        for last in range(1, 5):
            vs = [v for v in verts if v[3] == last]
            order = [vs[0]]; cur = vs[0]
            for i in range(5):
                cur = flip(cur, 2 if i % 2 == 0 else 3); order.append(cur)
            cx, cy = centers[last]
            for i, v in enumerate(order):
                ang = 2 * math.pi * i / 6
                init[v] = (cx + 0.8 * math.cos(ang), cy + 0.8 * math.sin(ang))
        pos = nx.kamada_kawai_layout(G, pos=init)
    cols = {2: "#1f77b4", 3: "#2ca02c", 4: "#d62728"}
    for v in verts:
        for k in range(2, n + 1):
            w = flip(v, k)
            if v < w:
                ax.plot([pos[v][0], pos[w][0]], [pos[v][1], pos[w][1]], color=cols[k], lw=1.3, zorder=1)
    ident = tuple(range(1, n + 1))
    for v in verts:
        ax.scatter(*pos[v], s=(150 if n == 3 else 40), zorder=2,
                   color=("#ffcc00" if v == ident else "white"), edgecolors="black", linewidths=0.8)
        if n == 3:
            ax.text(pos[v][0] * 1.28, pos[v][1] * 1.28, "".join(map(str, v)), ha="center", va="center", fontsize=9)
    ax.set_aspect("equal"); ax.axis("off")

fig, axs = plt.subplots(1, 2, figsize=(9, 4.4), gridspec_kw={"width_ratios": [1, 1.25]})
draw_pancake_graph(axs[0], 3); axs[0].set_title("$P_3$ (6 vertices)", pad=16)
draw_pancake_graph(axs[1], 4); axs[1].set_title("$P_4$ (24 vertices)")
from matplotlib.lines import Line2D
axs[1].legend(handles=[Line2D([0],[0],color=c,lw=2,label=l) for c,l in
              [("#1f77b4","$f_2$"),("#2ca02c","$f_3$"),("#d62728","$f_4$")]],
              loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(0.5, -0.08))
plt.tight_layout(); plt.savefig(OUT + "pancake_graphs.pdf"); plt.close()

# ---------- Fig : level distributions ----------
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for n in range(5, 11):
    lv = D[str(n)]["levels"]; tot = sum(lv)
    ax.plot(range(len(lv)), [100 * x / tot for x in lv], marker="o", ms=3, label=f"n={n}")
ax.set_xlabel("distance $d$ to the sorted stack"); ax.set_ylabel("% of the $n!$ stacks")
ax.legend(ncol=2, fontsize=8); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig(OUT + "level_distribution.pdf"); plt.close()

# ---------- Fig : gap distribution ----------
fig, axs = plt.subplots(1, 2, figsize=(9, 3.4))
ns = list(range(3, 11))
frac0 = [100 * D[str(n)]["gaps"][0] / sum(D[str(n)]["gaps"]) for n in ns]
axs[0].plot(ns, frac0, marker="o"); axs[0].set_xlabel("$n$"); axs[0].set_ylabel("% of stacks with $d=b$")
axs[0].grid(alpha=.3); axs[0].set_ylim(40, 90)
maxgap = [len(D[str(n)]["gaps"]) - 1 for n in ns]
axs[1].step(ns, maxgap, where="mid", marker="o", label="largest observed gap")
axs[1].plot(ns, [(n - 1) // 2 for n in ns], "--", label=r"$\lfloor (n-1)/2\rfloor$")
axs[1].set_xlabel("$n$"); axs[1].set_ylabel("$\\max_\\pi\\, (d-b)$"); axs[1].legend(); axs[1].grid(alpha=.3)
plt.tight_layout(); plt.savefig(OUT + "gap.pdf"); plt.close()

# ---------- Fig : IDA* benchmarks (table 6 du DM6) ----------
ns = [10, 12, 14, 16, 18]; nodes = [315, 918, 2047, 3429, 7374]
fact = [math.factorial(n) for n in ns]
fig, ax = plt.subplots(figsize=(6.2, 3.5))
ax.semilogy(ns, fact, marker="s", label="$n!$ (size of the BFS)")
ax.semilogy(ns, nodes, marker="o", label="IDA* nodes (mean over 30 stacks)")
ax.set_xlabel("$n$"); ax.grid(alpha=.3, which="both"); ax.legend()
plt.tight_layout(); plt.savefig(OUT + "ida_vs_bfs.pdf"); plt.close()
print("figures ok")
