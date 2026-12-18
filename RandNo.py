import random 

number = random.randint(1, 100)
tries = 0

print("guess the number")

while True:
    guess = int(input("your guess"))
    tries += 1

    if guess < number:
        print("too low ")
    elif guess > number:
        print("too high ")
    else:
        print(f"you guessed in {tries} no of turns")
        break