def main():
    msg= str(input("Enter a message"))
    convert(msg)


def convert(n):
    print(n.replace(":)", "🙂").replace(":(", "🙁"))