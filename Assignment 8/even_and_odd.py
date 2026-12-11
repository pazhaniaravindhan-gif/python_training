n = int(input())
arr = list(map(int, input().split()))

evens = []
odds = []

for num in arr:
    if num % 2 == 0:
        evens.append(str(num))
    else:
        odds.append(str(num))

print("Even:", " ".join(evens) if evens else "NONE")
print("Odd:", " ".join(odds) if odds else "NONE")
