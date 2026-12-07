floors = int(input())
floor = int(input())
n = int(input())

total = 0

for i in range(n):
    w = int(input())
    total += w

print("Total Weight:", total, "kg")

if total > 500:
    print("Lift Status: Overloaded")
    print("Lift Movement: Not Allowed")
else:
    print("Lift Status: Approved")

    p = int(input())

    for i in range(p):
        ch = input().upper()

        if ch == 'U':
            if floor < floors - 1:
                floor += 1
            else:
                print("Invalid Movement: Maximum Floor Reached")

        elif ch == 'D':
            if floor > 0:
                floor -= 1
            else:
                print("Invalid Movement: Ground Floor Reached")

    print("Final Floor:", floor)
