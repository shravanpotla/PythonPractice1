arr = list(map(int,input().split()))

largest = arr[0]
second = float('-inf')

for num in arr[1:]:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print(second)