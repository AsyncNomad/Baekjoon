import math

arr = list(map(int, input().split()))
identifier = 0

for i in range(len(arr)):
    identifier += int(math.pow(arr[i], 2))

print(identifier % 10)