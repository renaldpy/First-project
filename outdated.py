MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:
    date = input("Date: ").strip()
    if "/" in date:
        try:
            month,day,year = date.split('/')
            month = int(month)
            day = int(day)
            year = int(year)
            if day > 0  and day <31:
                if month >0 and month <12:
                    if year > 999:
                        print(f"{year:04}-{month:02}-{day:02}")
                        break
        except ValueError:
            pass
    else:
        try:
            month,day,year = date.replace(',', "").split()
            day = int(day)
            year = int(year)
            if day > 0 and day <31:
                if year > 999:
                    if month.title() in MONTHS:
                        month = month.index(month) + 1
                        print(f"{year}-{month:02}-{day:02}")
                        break
        except:
            pass






