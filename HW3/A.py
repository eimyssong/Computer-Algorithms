n = input()
visited = [0 for i in range(341)]

L = [[] for i in range(341)]
L[0].append(n)

visited[int(n,2)]=1
time = 1

for i in range(340):
    if '11111111' in L[i]:
        break
    else:
        for j in L[i]:
            if time % 4 == 0:
                rest = '0'+j[1:7]+'0'
                L[i+1].append(rest)
                visited[int(rest, 2)] = 1                                
            else:
                act1 = j[1:8]+j[0]
                if visited[int(act1, 2)] == 0:
                    L[i+1].append(act1)
                    visited[int(act1, 2)] = 1
                    
                act2 = j[7]+j[0:7]
                if visited[int(act2, 2)] == 0:
                    L[i+1].append(act2)
                    visited[int(act2, 2)] = 1
                    
                idx = j.rindex('0')
                act3 = j[0:idx]+'1'+j[idx+1:8]
                if visited[int(act3, 2)] == 0:
                    L[i+1].append(act3)
                    visited[int(act3, 2)] = 1
                act4='' 
                for m in range(8):
                    if j[m] == '0':
                        act4 += '1'
                    else:
                        act4 += '0'
                if visited[int(act4, 2)] == 0:
                    L[i+1].append(act4)
                    visited[int(act4, 2)] = 1
    time += 1


if i == 340:
    if '11111111' in L[341]:
        print(341)
    else:
        print(-1)
else:
    print(i)

