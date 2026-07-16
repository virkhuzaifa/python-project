
secret = 7
while True:
    guess = int(input("Enter your guess: "))
    if guess == secret:
        print("Correct! You guessed the number.")
        break
    elif guess > secret:
        print("Too High")
    else:
        print("Too Low")