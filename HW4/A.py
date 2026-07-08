import sys
N, K = map(int, sys.stdin.readline().split())

card = list(map(int, sys.stdin.readline().split()))
card.sort()

num = 0
ans = 0

idx = 0
while num < K:
    if idx < N and card[idx] <= num + 1:
        num = num + card[idx]
        idx += 1
    else:
        num = num+num+1
        ans += 1

print(ans)
