import random
import sys
while True:
    try:
        num = int(input("Level: "))
        rand_num = random.randint(1, num)
        print(rand_num)
        guess = int(input("Guess: "))

        if guess == rand_num:
            print("Just right!")
            sys.exit()
        elif guess > rand_num:
            print("Too large!")
        else:
            print("Too small!")

        while guess != rand_num:
            guess = int(input("Guess: "))
            if guess > rand_num:
                print("Too large!")
            elif guess < rand_num:
                print("Too small!")

        print("Just right!")
        sys.exit()

    except ValueError:
        print("number is not an integer")