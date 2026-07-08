import sys

n,e,k,t = map(int, sys.stdin.readline().split())


w = [[0 for i in range(n)] for j in range(n)]
for i in range(e):
    a,b,c = map(int, sys.stdin.readline().split())
    w[a-1][b-1] = c
    w[b-1][a-1] = c


bike = [0 for i in range(k)]
for i in range(k):
    bike[i] = int(sys.stdin.readline()) - 1


unvisited = [i for i in range(n)] #unvisited인 노드의 번호를 저장함
INF = int(1e9)
d = [INF for i in range(n)]
d[0] = 0

while len(unvisited) != 0:
    small = d[unvisited[0]]
    idx = 0
    
    for i in range(len(unvisited)):
        if small > d[unvisited[i]]:
            small = d[unvisited[i]]
            idx = i
    
    for j in range(n):
        if w[unvisited[idx]][j] != 0:
            if unvisited[idx] in bike and small>=t:
                d[j] = min(d[j], small + w[unvisited[idx]][j]/2)
            else:
                d[j] = min(d[j], small + w[unvisited[idx]][j])
    del unvisited[idx]

if d[n-1] == INF:
    print(-1)
else:
    print(round(d[n-1]))
