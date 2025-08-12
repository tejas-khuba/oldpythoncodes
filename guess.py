import random
secret_number=random.randint(1,25)
for guess_count in range(1,6):
    user_guess=int(input("Take a guess: "))
    if user_guess>secret_number:
        print("your guess is greater than the secret number")
    elif user_guess<secret_number:
        print("your guess is smaller than the secret number")
    else:
        print("Yes! you guessed it right. You won")
        break
else:
    print("You are out of guesses") 
    