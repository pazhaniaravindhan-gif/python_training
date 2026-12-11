n = int(input())
arr = list(map(int, input().split()))
parts = input().split()

op = parts[0]
i = int(parts[1])

if op == "D":
    arr.pop(i)
elif op == "U":
    x = int(parts[2])
    arr[i] = x

if len(arr) == 0:
    print("EMPTY")
else:
    print(" ".join(map(str, arr)))
