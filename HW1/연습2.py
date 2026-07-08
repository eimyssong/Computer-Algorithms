def power(A, n):
    res = 1
    if n == 1:
        return A
    
    res = power(A, n // 2)
    if n % 2 == 0:
        return res * res
    else:
        return res * res * A


print(power(5, 3))
