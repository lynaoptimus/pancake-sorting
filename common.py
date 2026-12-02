from collections import deque

def flip(p, k):
    return p[:k][::-1] + p[k:]

def bfs(n):
    s = tuple(range(1, n + 1)); dist = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        for k in range(2, n + 1):
            v = flip(u, k)
            if v not in dist:
                dist[v] = dist[u] + 1; q.append(v)
    return dist

def breakpoints(p):
    q = tuple(p) + (len(p) + 1,)
    return sum(1 for i in range(len(p)) if abs(q[i] - q[i + 1]) != 1)
