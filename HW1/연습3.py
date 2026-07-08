def count(stock_prices):
    res = [0] * len(stock_prices)
    enum = list(enumerate(stock_prices))

    mergeSort(enum, 0, len(stock_prices) - 1, res)
    return res

def mergeSort(enum, start, end, res):
    if start >= end: return

    a =

    mergeSort(enum, start, a, res)
    mergeSort(enum, a + 1, end, res)
    merge(enum, start, a, end, res)

def merge(enum, start, a, end, res):
    p, q = start, a + 1
    count = 0
    temp = []

    while p <= a and q <= end:
        if :
            temp.append()
            res[] += 
            p += 1
        else:
            temp.append()
            count =
            q += 1

    while p <= a:
        temp.append()
        res[] += 
        p += 1

    while q <= end:
        temp.append()
        q += 1

    enum[] = temp


stock_prices = [5, 2, 6, 1, 2, 3, 5]

print(count(stock_prices))
