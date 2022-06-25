greet = str(input("Greeting : "))
greet = greet.lower().strip()
if "hello" in greet:
    print("$0")
elif greet.startswith("h") == True:
    print("$20")
else:
    print("$100")
