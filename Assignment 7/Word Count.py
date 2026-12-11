line = int(input())
count = 0
in_word = False

for ch in line:
    if ch == ' ' or ch == '\t':
        in_word = False
    elif not in_word:
        count += 1
        in_word = True
print(count)