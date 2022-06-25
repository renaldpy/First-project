greet = str(input("Greeting : "))
greet = greet.lower()
if "hello" in greet:
    print("$0")
elif "h" in greet:
    print("$20")
else:
    print("$100")