N = True
while N:
    try:
        exp = str(input("Fraction: ")).split('/')
        x = exp[0:1]
        z = exp[1:2]
        exp = list(map(int, exp))

        x = str(x).strip("[']")
        z = str(z).strip("[']")
        x = int(x)
        z = int(z)

        while True:
            if x > z or z == 0:
                exp = str(input("Fraction: ")).split('/')
                x = exp[0:1]
                z = exp[1:2]
                exp = list(map(int, exp))

                x = str(x).strip("[']")
                z = str(z).strip("[']")
                x = int(x)
                z = int(z)
            else:
                break


        ans = round(float(x/z*100))

        if x == z or ans == 99:
            ans = 'F'

        elif x == 0 or ans == 1:
            ans = 'E'

        else:
            ans = str(ans)
            ans = ans + "%"
        print(ans)
        N = False



    except ValueError:
        print("x is not an integer")

    except ZeroDivisionError:
        print("x is not divisible by 0")

    else:
        break






