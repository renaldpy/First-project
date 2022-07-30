from datetime import date, datetime
import sys
import inflect
p = inflect.engine()

class Date:
    def __init__(self,year,month,day):
        self.day = day
        self.month = month
        self.year = year

    def __str__(self):
        x = self.year*525600 + self.month*43800 + self.day*1440
        return str(x)

    def __sub__(self, other):
        year = (self.year - other.year)
        month = (self.month - other.month)
        day = (self.day - other.day)
        return Date(year,month,day)


def main():
    today = date.today()

    year_1,month_1,day_1 = str(today).split("-")
    TODAY = Date(int(year_1),int(month_1),int(day_1))

    inp_date = input("Date of Birth: ")
    format_check(inp_date)
    year_2,month_2,day_2 = inp_date.split("-")
    BIRTHDAY = Date(int(year_2),int(month_2),int(day_2))

    print(inflect((TODAY - BIRTHDAY)))


def inflect(x):
    return f"{str(p.number_to_words(x)).capitalize()} minutes, andword='' "


def format_check(s):
    try:
        datetime.strptime(s, '%Y-%m-%d')
    except ValueError:
        sys.exit("Invalid Date")


if __name__ == "__main__":
    main()