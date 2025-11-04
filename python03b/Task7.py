number = int(input("Enter a number: "))
total = 0
odd_numbers = []
for i in range(1, number + 1):
    if i % 2 == 1:
        total += i
        odd_numbers.append(str(i))
print(f"The sum of odd numbers from 1 to {number} is {total}")
print("Verification:", "+".join(odd_numbers), "=", total, "✓")
