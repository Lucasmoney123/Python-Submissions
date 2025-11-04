text = input("Enter some text: ")
vowel_count = 0

for char in text:
    if char in "aA":
        vowel_count += 1

print(f"The letter 'a' appears: {vowel_count}")
