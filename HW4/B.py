import sys

N, M = map(int, sys.stdin.readline().split())
n = int(N*(N-1)/2)
table = [[] for i in range(n)]

INF = int(1e9)
k = [INF for i in range(N)]
k[0] = 0
reach = [0 for i in range(N)]
ans = 0

for i in range(n):
    a, b, c = map(int, sys.stdin.readline().split())
    table[i] = [a, b, c]


while not all(reach):
    m2 = reach.index(0)
    m1 = k[m2]
    for i in range(N):
        if (reach[i] == 0) and (m1 > k[i]):
            m1 = k[i]
            m2 = i
    ans += m1
    for j in range(n):
        if m2 == table[j][0]:
            k[table[j][1]] = min(k[table[j][1]], table[j][2])
        elif m2 == table[j][1]:
            k[table[j][0]] = min(k[table[j][0]], table[j][2])
    reach[m2] = 1

if ans > M:
    print(-1)
else:
    print(ans)
