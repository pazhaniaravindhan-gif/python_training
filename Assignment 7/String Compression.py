s = input().strip()

if not s:
    print("")
else:
    result = []
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result.append(f"{s[i - 1]}{count}")
            count = 1

    # Append the last consecutive group
    result.append(f"{s[-1]}{count}")
    print("".join(result))