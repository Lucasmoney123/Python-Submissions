number = int(input("Enter a number: "))

product = 1
count = 1

while count <= number:
    product *= count
    count += 1

print(f"{number}! = {product}")
