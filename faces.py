def main():
    msg= str(input("Enter a message"))
    convert(msg)


def convert(msg):
    print(msg.replace(":)", "🙂").replace(":(", "🙁"))