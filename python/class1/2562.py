arr = list()
for i in range(9):
    arr.append(int(input()))

index = 0
max = 0
for i in range(len(arr)):
    if arr[i] > max:
        max = arr[i]
        index = i + 1
print(max)
print(index)