s = input()

upper = False
lower = False
digit = False
special = False

for i in s:
    if i.isupper():
        upper = True
    elif i.islower():
        lower = True
    elif i.isdigit():
        digit = True
    elif i in "@#$!":
        special = True

if len(s) >= 8 and upper and lower and digit and special:
    print("Strong Password")
else:
    print("Weak Password")
