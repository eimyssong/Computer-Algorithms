import math
import random

x=int(input())

while True:
    result = 0
    for i in range(math.ceil(x)):
        result += random.randrange(0,2)
        
    if (result>0) and (result<=x):
        #print(result)
        break

a=[(1, 3), (3, 4)]
print(len(a))
a.append((2, 4))
print(a)
print(4/2)
print(5/2)

b=[]
if len(b) == 0:
    print("dkdkd")
