while True:
    try:
        exp = str(input("Fraction: "))
        x = int(exp[0:1])
        y = exp[1:2]
        z = int(exp[2:3])


    except ValueError:
        print("x is not an integer")

    except ZeroDivisionError:
        print("x is not divisible by 0")

    else:
        break


ans = int(x/z*100)

if x == z:
    ans = 'F'
elif x == 0:
    ans = 'E'
else:
    ans = str(ans)
    ans = ans + "%"
print(ans)







