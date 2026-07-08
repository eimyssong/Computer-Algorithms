import sys

N, k, T = map(int, sys.stdin.readline().split())
task = []
for i in range(N):
    task.append(int(sys.stdin.readline()))

INF = int(1e9)
time = [[INF for i in range(k + 1)] for j in range(1 << N)]
time[0][0] = 0  
    
for done in range(1 << N): 
    for used in range(k): 
        if time[done][used] == INF:
            continue
          
        for i in range(N):
            if done & (1 << i): 
                continue
                
            new = done | (1 << i) 
            new_time = time[done][used] + task[i]  
            time[new][used] = min(time[new][used], new_time)
                
            if used + 1 <= k: 
                time[new][used + 1] = min(time[new][used + 1], max(time[done][used], task[i]))
    

min_time = min(time[(1 << N) - 1][:k + 1])
    
    
if min_time > T:
    print(-1) 
else:
    print(T - min_time)
