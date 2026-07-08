N,M = map(int, input().split()) 
 
plan = [[[0 for z in range(10)] for y in range(M+1)] for x in range(N)]
for i in range(min(10, M+1)):
    plan[0][M-i][i] = 1

for i in range(1, N):
    for j in range(M+1):
        for k in range(10):
            if k==0:
                plan[i][j][k] = plan[i-1][j][1]
            elif k!=0:
                for m in range(k-1, k+1+1):
                    if m<=9 and j+k<=M:
                        plan[i][j][k] += plan[i-1][j+k][m]

res = 0
for i in range(M+1):
    for j in range(10):
        res += plan[N-1][i][j]
print(res)
