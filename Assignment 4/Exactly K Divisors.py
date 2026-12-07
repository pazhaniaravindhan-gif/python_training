n, k = map(int, input().split())

num = n + 1

while True:
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == k:
        print(num)
        break

    num += 1
