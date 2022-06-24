def main():
    msg= str(input("Enter a message"))
    convert(msg)


def convert(x):
    print(x.replace(":)", "🙂").replace(":(", "🙁"))
    main()