while True:
    try:
        exp = str(input("Fraction: ")).split('/')
        x = exp[0:1]
        z = exp[1:2]
        exp = list(map(int, exp))



    except ValueError:
        print("x is not an integer")

    except ZeroDivisionError:
        print("x is not divisible by 0")

    else:
        break

x = str(x).strip("[']")
z = str(z).strip("[']")
x = int(x)
z = int(z)

ans = round(float(x/z*100))

if x == z:
    ans = 'F'
elif x == 0:
    ans = 'E'
else:
    ans = str(ans)
    ans = ans + "%"
print(ans)




