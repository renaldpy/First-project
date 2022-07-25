from validators import email

def main():
    inp = str(input("Input: ")).strip()
    print(valid(inp))

def valid(s):
    if email(s):
        return "Valid"
    else:
        return "Invalid"

if __name__ == "__main__":
    main()
