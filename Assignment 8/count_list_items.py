line = input().strip()

if line == "":
    print(0)
else:
    count = 0
    for _ in line.split():
        count += 1
    print(count)
