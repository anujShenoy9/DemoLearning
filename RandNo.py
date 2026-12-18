import random #this is a lib for ranom no

number = random.randint(1, 100) #helps to random a no from1-100
tries = 0#start from 0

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