from datetime import date, datetime
import sys
import inflect
p = inflect.engine()


def main():
    today = date.today()

    year_1,month_1,day_1 = str(today).split("-")
    TODAY = date(int(year_1), int(month_1), int(day_1))

    inp_date = input("Date of Birth: ")
    format_check(inp_date)
    year_2,month_2,day_2 = inp_date.split("-")
    BIRTHDAY = date(int(year_2), int(month_2), int(day_2))
    delta = TODAY - BIRTHDAY
    print(inflect((round(delta.total_seconds()/60))))


def inflect(x):
    return f"{str(p.number_to_words(x,andword='')).capitalize()} minutes"


def format_check(s):
    try:
        datetime.strptime(s, '%Y-%m-%d')
    except ValueError:
        sys.exit("Invalid Date")


if __name__ == "__main__":
    main()