secret_number = 42
n = secret_number
g = int(input("Guess the number between 1 and 100: "))
while g != n:
    if g < n:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    g = int(input("Guess the number between 1 and 100: "))
print("Congratulations! You guessed", n, "correctly.")

