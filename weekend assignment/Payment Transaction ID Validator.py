n = input()

if len(n) == 6 and n.isdigit():
    total = sum(int(i) for i in n)
    even = sum(int(i) % 2 == 0 for i in n)

    if total % 3 == 0 and n[0] != n[-1] and even >= 2:
        print("Valid Transaction ID")
    else:
        print("Invalid Transaction ID")
else:
    print("Invalid Transaction ID")
