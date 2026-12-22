import random

number = random.randint(1, 100)

tries = 0

while True:
    guess = int(input("guess karo (1 se 100):"))
    tries = tries + 1


    if guess == number:
        print("sahi ! App",tries, "jeet gaye !")
        break
    elif guess < number:
        print("Thoda bada socho")
    else:
        print("Thoda chhota number socho")
