A =  [1, 2, 3, 4, 3, 2, 1]

higher = []
for i in range (len(A)):
    h = 0
    present = A[i]
    for j in range(i, len(A)):
        if A[j] < present:
            h += 1
    higher.append(h)

print(higher)
