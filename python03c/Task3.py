vowels = 0
consonants = 0

text = input("Enter text: ")

for char in text:
    if char.isalpha():
        char = char.lower()
        if char in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
