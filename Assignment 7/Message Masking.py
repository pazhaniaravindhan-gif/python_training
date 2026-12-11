num = input().strip()

if len(num) <= 4:
    print(num)
else:
    masked = "*" * (len(num) - 4) + num[-4:]
    print(masked)