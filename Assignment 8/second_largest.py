n = int(input())
arr = list(map(int, input().split()))

largest = None
second_largest = None

for num in arr:
    if largest is None or num > largest:
        if largest is not None and num != largest:
            second_largest = largest
        largest = num
    elif num != largest and (second_largest is None or num > second_largest):
        second_largest = num

if second_largest is None:
    print("NONE")
else:
    print(second_largest)
