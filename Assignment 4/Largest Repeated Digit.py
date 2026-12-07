n = input()
largest = -1

for i in range(10):
    if n.count(str(i)) > 1:
        largest = i

print(largest)
