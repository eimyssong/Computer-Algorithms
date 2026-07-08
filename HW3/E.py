import sys
 
m = int(sys.stdin.readline())
f = [[[0,0], [0,0]] for i in range(m)]
 
for i in range(m):
    a,b,c,d = map(int, sys.stdin.readline().split())
    f[i] = [[a, b], [c, d]]
 
same = []
for i in range(m):
    for j in range(2):
        v = f[i][j]
        for k in range(m):
            if v in f[k] and f[i][1-j] in f[k] and k!=i:
                same.append(i)
                same.append(k)
e = []
for i in range(m):
    if i not in same:
        e.append(f[i])
 
n = len(e)
 
wrong = [0 for i in range(n)]
 
for i in range(n):
    for j in range(2):
        v = e[i][j]
        edge = 0
        for k in range(n):
            if v in e[k] and k!=i:
                edge += 1
                 
        if edge < 1:
            wrong[i] = 1
num = wrong.count(1)
 
while True:
    for i in range(n):
        if wrong[i] == 1:
            for j in range(2):
                v = e[i][j]
                for k in range(n):
                    if v in e[k] and k!=i:
                        wrong[k] = 1
    if num == wrong.count(1):
        break
    else:
        num = wrong.count(1)
 
while 1 in wrong:
    idx = wrong.index(1)
    del wrong[idx]
    del e[idx]

node = []
def search(v, p, q):
    node.append(e[p][q])
    w = e[p][1-q]
    visited[p] = 2
    for i in range(len(e)):
        if w in e[i] and i!=p and visited[i]==0:
            search(w, i, e[i].index(w))
    visited[p] = 1
    return 0

visited = [0 for i in range(len(e))]
count = 0
while 0 in visited:
    idx = visited.index(0)
    search(e[idx][0], idx, 0)
    count += 1

plus = 0
for i in range(len(node)):
    for j in range(len(node)):
        if i!=j and node[i]==node[j]:
            plus += 1

if plus>1:
    count -= 1

print(count)
