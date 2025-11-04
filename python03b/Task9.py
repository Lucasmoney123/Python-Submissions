count = int(input("How many numbers? "))
total = 0
for i in range(1, count + 1):
    num = float(input(f"Enter number {i}: "))
    total += num
average = total / count
print(f"The average is {average}")
