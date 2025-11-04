correct_password = "python123"

while True:
    password = input("Enter password: ")
    if password == correct_password:
        print("Access granted!")
        break
    else:
        print("Incorrect! Try again.")
