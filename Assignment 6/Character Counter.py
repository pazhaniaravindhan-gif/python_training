line = input()
upper = 0
lower = 0
digits = 0
special = 0
for ch in line:
    if "A" <= ch <= "Z":
        upper += 1
    elif "a" <= ch <= "z":
        lower += 1
    elif "0" <= ch <= "9":
        digits += 1
    else:
        special += 1
print(upper)
print(lower)
print(digits)
print(special)
