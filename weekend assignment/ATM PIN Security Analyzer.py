pin = input()

if len(pin) == 4 and pin.isdigit():
    a, b, c, d = map(int, pin)

    if (len(set(pin)) != 1 and
        a + b != c + d and
        any(int(x) % 2 == 0 for x in pin) and
        any(int(x) % 2 != 0 for x in pin)):
        print("Secure PIN")
    else:
        print("Weak PIN")
else:
    print("Weak PIN")
