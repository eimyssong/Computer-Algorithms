import sys
INF = int(1e9)

def edmonds_karp(capacity, source, sink):
    flow = [[0] * len(capacity) for _ in range(len(capacity))]
    total_flow = 0
    parent = [-1] * len(capacity)

    while True:
        visited = [False] * len(capacity)
        L = [[] for i in range(N*N)]
        L[0] = [source]
        visited[source] = True
        for i in range(N*N):
            for j in range(len(L[i])):
                for k in range(N*N):
                    e = L[i][j]
                    if capacity[e][k]-flow[e][k] > 0 and visited[k] == False:
                        L[i+1].append(k)
                        visited[k] = True
                        parent[k] = e
                        if k == sink:
                            break
        #print("a")
        if parent[sink] == -1:
            break
        path_flow = INF
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, capacity[u][v] - flow[u][v])
            v = u

        v = sink
        while v != source:
            u = parent[v]
            flow[u][v] += path_flow
            flow[v][u] -= path_flow
            v = u

        total_flow += path_flow

    return total_flow

N, M = map(int, input().split()) 
sx, sy, ex, ey = map(int, input().split())
obstacles = [tuple(map(int, input().split())) for _ in range(M)]


size = N * N
capacity = [[0] * size for _ in range(size)]


def to_node(x, y):
    return x * N + y


dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]

for x in range(N):
    for y in range(N):
        if (x, y) in obstacles:
            continue
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]
            if 0 <= nx < N and 0 <= ny < N and (nx, ny) not in obstacles:
                capacity[to_node(x, y)][to_node(nx, ny)] = 1


source = to_node(sx, sy)
sink = to_node(ex, ey)
max_flow = edmonds_karp(capacity, source, sink)


if max_flow == 0:
    print(0)
elif max_flow >= INF:
    print(-1)
else:
    print(max_flow)
