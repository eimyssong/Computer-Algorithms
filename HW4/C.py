import sys

N, M, K = map(int, sys.stdin.readline().split())
capacity = [[0 for i in range(N)] for i in range(N)]
C = []
flow = [[0 for i in range(N)] for i in range(N)]
reach = [0 for i in range(N)]
INF = int(1e9)

for i in range(M):
    a, b, c = map(int, sys.stdin.readline().split())
    capacity[a][b] = c
    capacity[b][a] = c
    C.append(c)

#print(capacity)
result = 0
ans1 = 1
ans2 = 0

while True:
    reach = [-1 for i in range(N)]
    L = [[] for i in range(N)]
    L[0] = [0]
    for i in range(N):
        for j in range(len(L[i])):
            for k in range(N):
                e = L[i][j]
                if capacity[e][k]-flow[e][k] > 0 and reach[k] == -1:
                    L[i+1].append(k)
                    reach[k] = e
                    if k == N-1:
                        break
                    
    if reach[N-1] == -1:
        break
    f = INF
    i = N-1
    while i!=0:
        f = min(f, capacity[reach[i]][i] - flow[reach[i]][i])
        i=reach[i]
    i = N-1
    while i!=0:
        flow[reach[i]][i] += f
        flow[i][reach[i]] -= f
        if capacity[reach[i]][i] - flow[reach[i]][i] == 0:
            ans2 = 1
        i=reach[i]
        
    if f not in C or f >= K:
        ans1 = 0

    result += f
    #print(f)

print(ans2)
#print(flow)
#print(reach)
if ans1 == 0 or ans2 == 0:
    print(-1)
else:
    print(result)
