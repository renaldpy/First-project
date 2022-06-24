def main():
    msg= str(input("Enter a message \n"))
    convert(msg)



def convert(x):
    print(x.replace(":)", "🙂").replace(":(", "🙁"))

main()