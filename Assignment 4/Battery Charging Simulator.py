n = int(input())
battery = 30

for i in range(n):
    ch = input().upper()

    if ch == 'C':
        battery += 10
    elif ch == 'U':
        battery -= 15
    elif ch == 'S':
        break

    battery = max(0, min(100, battery))

    if battery == 100:
        break

print("Final Battery:", str(battery) + "%")
