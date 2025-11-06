import random 

print("Welcome to the Number Guessing Game!")
print("Try to guess the number between 1 and 100.")

guess_number = random.randint(1,100)
count = 0
while True:
    try:
        guess = int(input("Enter your guess:"))
        count += 1
        if guess < guess_number:
           print("Too low!")
        elif guess > guess_number:
            print("Too high!")
        else:
            print(f"Congratulations! You've guessed the number in {count} attempts.")
            break
    except ValueError:
        print("Not a valid number.")