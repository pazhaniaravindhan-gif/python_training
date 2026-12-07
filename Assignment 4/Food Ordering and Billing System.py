total = 0
count = 0

while True:
    n = int(input())

    if n == 1:
        total += 120
        count += 1
    elif n == 2:
        total += 250
        count += 1
    elif n == 3:
        total += 100
        count += 1
    elif n == 4:
        total += 80
        count += 1
    elif n == 5:
        break
    else:
        print("Invalid Choice")

discount = 0

if total > 500:
    discount = total * 0.10

print("Total Items:", count)
print("Total Bill:", total)
print("Discount:", int(discount))
print("Final Bill:", int(total - discount))
