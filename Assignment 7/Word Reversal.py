words = input().split()
reversed_words = [w[::-1] for w in words]
print(" ".join(reversed_words))