import sys


def main():
    check()
    if check() == True:
        print(lines())


def check():
    try:
        if len(sys.argv[:]) < 2:
            sys.exit("Too few command-line arguments")
        elif len(sys.argv[:]) > 2:
            sys.exit("Too many command-line arguments")
        elif sys.argv[1].endswith(".py") == False:
            sys.exit("Not a Python file")
        else:
            return True
    except FileNotFoundError:
        sys.exit("File does not exist")



def lines():
    line_count = 0
    with open(sys.argv[1], "r") as file:
        lines = file.readlines()


    for line in lines:
        if  line.lstrip() == "":
            continue
        elif line.lstrip().startswith("#") == True:
            continue
        else:
            line_count += 1

    return line_count



if __name__ == "__main__":
    main()
