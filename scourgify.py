import sys
import csv


def main():
    check()
    if check():
        scourge()


def check():
    try:
        if len(sys.argv[:]) < 3:
            sys.exit("Too few command-line arguments")
        elif len(sys.argv[:]) > 3:
            sys.exit("Too many command-line arguments")
        elif sys.argv[1].endswith(".csv") == False:
            sys.exit("Not a CSV file")
        else:
            return True
    except FileNotFoundError:
        sys.exit(f"Could not read {sys.argv[1]}")


def scourge():
    students = []

    with open("before.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append({"name": row["name"], "house": row["house"]})

    for student in students:
        lname,fname = str(student['name']).split(',')
        house = student['house']
        with open("after.csv", "a") as file:
            writer = csv.writer(file)
            writer.writerow([fname, lname, house])



if __name__ == "__main__":
    main()