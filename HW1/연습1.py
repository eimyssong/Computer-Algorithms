def count(stock_prices):
    res = [0] * len(stock_prices)
    enum = list(enumerate(stock_prices))

    mergeSort(enum, 0, len(stock_prices) - 1, res)
    return res

def mergeSort(enum, start, end, res):
    if start >= end: return

    a = (start + end) // 2

    mergeSort(enum, start, a, res)
    mergeSort(enum, a + 1, end, res)
    merge(enum, start, a, end, res)

def merge(enum, start, a, end, res):
    p, q = start, a + 1
    count = 0
    temp = []

    while p <= a and q <= end:
        if enum[p][1] <= enum[q][1]:
            temp.append(enum[p])
            res[enum[p][0]] += count
            p += 1
        else:
            temp.append(enum[q])
            count = count + 1
            q += 1

    while p <= a:
        temp.append(enum[p])
        res[enum[p][0]] += count
        p += 1

    while q <= end:
        temp.append(enum[q])
        q += 1
        
    enum[start : end + 1] = temp


stock_prices = [1, 2, 3, 4, 3, 2, 1]

print(count(stock_prices))
