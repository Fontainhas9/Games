import random

def guess(x):
    random_number = random.randint(1,x)
    guess = 0
    while guess != random_number:
        guess = int(input(f"Input a number between 1 and {x}: "))
        print(guess)
        if guess < random_number:
            print("Too low")
        elif guess > random_number:
            print("Too high")
    print(f"Congratulations, you have guessed the number {random_number}")


guess(10)