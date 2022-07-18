import sys
from tabulate import tabulate
import csv


def main():
    check()
    if check():
        menu()


def check():
    try:
        if len(sys.argv[:]) < 1:
            sys.exit("Too few command-line arguments")
        elif len(sys.argv[:]) > 2:
            sys.exit("Too many command-line arguments")
        elif sys.argv[1].endswith(".csv") == False:
            sys.exit("Not a CSV file")
        else:
            return True
    except FileNotFoundError:
        sys.exit("File does not exist")



def menu():
    with open(sys.argv[1], "r") as csv_file:
        table = csv.DictReader(csv_file, delimiter=",")
        # Pass the table as a dict and tell tabulate to use "keys" as headers.
        print(tabulate(table, headers="keys", tablefmt="grid"))



if __name__ == "__main__":
    main()
