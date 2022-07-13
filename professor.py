import random


def main():
    score = 10
    X,Y,F = generate_integer(get_level())
    for _ in range(10):
        try:
            EEE_count = 0
            X,Y,F = generate_integer(F)
            ans = input(f"{X} + {Y} = ")
            ans = str(ans)
            if ans.isdigit():
                ans = int(ans)



            while ans != (X + Y):
                print("EEE")
                EEE_count += 1
                print(EEE_count)
                if EEE_count == 3:
                    score -= 1
                    print(f"{X} + {Y} = {X+Y}")
                    break

                ans = input(f"{X} + {Y} = ")
                ans = str(ans)
                if ans.isdigit():
                    ans = int(ans)

        except ValueError:
            score -= 1
            continue

    print("score", score)


def get_level():
    while True:
        try:
            lev = int(input())
            while lev > 3 or lev < 1:
                lev = int(input())
            return lev

        except ValueError:
            continue





def generate_integer(level):
    if level == 1:
        X = random.randint(0,9)
        Y = random.randint(0,9)
        F = 1
    elif level == 2:
        X = random.randint(10,99)
        Y = random.randint(10,99)
        F = 2
    elif level == 3:
        X = random.randint(100,999)
        Y = random.randint(100,999)
        F = 3

    return X,Y,F



if __name__ == "__main__":
    main()