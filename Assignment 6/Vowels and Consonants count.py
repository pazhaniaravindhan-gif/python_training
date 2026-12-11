text = input()
vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0
for ch in text:
    if ch in vowels:
        vowel_count += 1
    elif ch.isalpha():
        consonant_count += 1
print(vowel_count, consonant_count)
