r, c = map(int, input().split())

product = 1
for i in range(r):
    row = list(map(int, input().split()))
    for j in range(c):
        if i == 0 or i == r - 1 or j == 0 or j == c - 1:
            product *= row[j]

print(product)
