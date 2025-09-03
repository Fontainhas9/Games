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

def computer_guess(x):
    low = 1
    high = x
    feedback = ''
    while feedback != 'c':
        if low != high :
            guess = random.randint(low, high)
        else:
            guess = low
        feedback = input(f"Is {guess} too high (H), too low (L), ou correct (C)?").lower()
        if feedback == 'h':
            high = guess - 1
        elif feedback == 'l':
            low = guess + 1
    print('Yay! The computer guesses your number {guess}, correctly')


computer_guess(10)