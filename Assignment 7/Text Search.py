paragraph = input().strip()
target = input().strip().lower()

# Replace punctuation with spaces so words separate cleanly
cleaned = ""
for ch in paragraph:
    if ch.isalnum() or ch.isspace():
        cleaned += ch
    else:
        cleaned += " "

words = cleaned.lower().split()

count = 0
for word in words:
    if word == target:
        count += 1

if count > 0:
    print("Found: Yes")
else:
    print("Found: No")
print("Occurrences:", count)