line = input()
upper_str = line.upper()
lower_str = line.lower()
title_parts = []
for word in line.split(" "):
    if word:
        title_parts.append(word[0].upper() + word[1:].lower())
    else:
        title_parts.append("")
title_str = " ".join(title_parts)
print(upper_str)
print(lower_str)
print(title_str)
