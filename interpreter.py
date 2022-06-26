exp = str(input("Enter things"))
x,y,z = exp.split(" ")
x = float(x)
z = float(z)
if y == "+":
    ans = x+z
elif y =="-":
    ans = x-z
elif y =="*":
    ans = x*z
else:
    ans = x/z
print(ans)