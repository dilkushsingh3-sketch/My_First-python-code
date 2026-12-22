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
        print("Number isse BADA hai,upar jao")
    else:
        print("Number isse CHHOTA hai, neeche jao")
