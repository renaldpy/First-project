def main():
    t_ime= str(input("What time is it?"))
    convert(t_ime)


def convert(time):
    hrs, min = time.split(":")
    hrs = int(hrs)
    min = int(min)
    if hrs >=7 and hrs <= 8 and min >= 0 and min <= 59:
        print("breakfast time")
    elif hrs >= 12 and hrs <= 13 and min >= 0 and min <= 59:
        print("lunch time")
    elif hrs >= 18 and hrs <= 19 and min >= 0 and min <= 59:
        print("dinner time")


if __name__ == "__main__":
    main()