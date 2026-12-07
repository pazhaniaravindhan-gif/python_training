l, r = map(int, input().split())
c3 = 0
c5 = 0
total = 0
print("Numbers:", end=" ")
for i in range(l, r + 1):
    if i % 3 == 0 and i % 5 == 0:
        print(i, end=" ")
        total += i
    elif i % 3 == 0:
        c3 += 1
    elif i % 5 == 0:
        c5 += 1
print("\nCount Divisible by 3 Only:", c3)
print("Count Divisible by 5 Only:", c5)
print("Sum Divisible by Both:", total)
