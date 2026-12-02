"""IDA* avec h = nombre de breakpoints (pas de retournement immediatement annule)."""
from common import flip, breakpoints

def ida_star(p0):
    n = len(p0); ident = tuple(range(1, n + 1))
    nodes = [0]
    def dfs(p, t, T, last):
        nodes[0] += 1
        if p == ident: return t
        for k in range(2, n + 1):
            if k == last: continue
            q = flip(p, k)
            if t + 1 + breakpoints(q) <= T:
                r = dfs(q, t + 1, T, k)
                if r is not None: return r
        return None
    T = breakpoints(p0)
    while True:
        r = dfs(p0, 0, T, None)
        if r is not None: return r, nodes[0]
        T += 1

if __name__ == "__main__":
    for n in (3, 5, 7, 9, 11, 13):
        p = []
        for i in range(1, n + 1, 2):
            p += [i, i + 1] if False else []
        # pile (1,3,2,5,4,...,n,n-1)
        p = [1]
        for i in range(2, n, 2):
            p += [i + 1, i]
        p = tuple(p)
        d, nodes = ida_star(p)
        print(f"n={n}: {p}\n   b={breakpoints(p)} (n+1)/2={(n+1)//2}  d={d}  gap={d-breakpoints(p)}  nodes={nodes}", flush=True)
