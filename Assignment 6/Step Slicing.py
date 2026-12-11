t = int(input())
for i in range(1, t + 1):
    s, k = input().split()
    k = int(k)
    print(s[::k])
