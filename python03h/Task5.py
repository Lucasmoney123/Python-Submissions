import random

wins = 0
losses = 0

print("Welcome to the Higher or Lower Game!")

current = random.randint(1, 100)

while True:
    print(f"\nCurrent number: {current}")
    guess = input("Will the next number be (h)igher or (l)ower? ").lower()

    if guess not in ['h', 'l']:
        print("Please enter 'h' for higher or 'l' for lower.")
        continue

    next_num = random.randint(1, 100)
    print(f"Next number: {next_num}")

    if (guess == 'h' and next_num > current) or (guess == 'l' and next_num < current):
        print("You win!")
        wins += 1
    elif next_num == current:
        print("It's a tie! No win or loss.")
    else:
        print("You lose!")
        losses += 1

    current = next_num
    print(f"Score: {wins} wins, {losses} losses")

    play_again = input("Play again? (y/n): ").lower()
    if play_again != 'y':
        print("Thanks for playing!")
        break
