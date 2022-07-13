import random


def main():
    score = 10
    level = get_level()
    for _ in range(10):
        try:
            EEE_count = 0
            X = generate_integer(level)
            Y = generate_integer(level)
            ans = input(f"{X} + {Y} =")
            ans = str(ans)
            if ans.isdigit():
                ans = int(ans)



            while ans != (X + Y):
                print("EEE")
                EEE_count += 1
                if EEE_count == 3:
                    score -= 1
                    print(f"{X} + {Y} = {X+Y}")
                    break

                ans = input(f"{X} + {Y} =")
                ans = str(ans)
                if ans.isdigit():
                    ans = int(ans)

        except ValueError:
            continue

    print("score", score)


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            # If the level falls outside 1 - 3, prompt the user again
            if level <= 3 and level > 0:
                return level

        except ValueError:
            continue





def generate_integer(level):
    if level == 1:
        return int(random.randint(0,10))
    elif level == 2:
        return int(random.randint(10,99))
    else:
        return int(random.randint(100,999))





if __name__ == "__main__":
    main()