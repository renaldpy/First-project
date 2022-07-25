import re
import sys


def main():
    print(convert(input("Hours: ")))

#grp 1 == 1st hour
#grp 2 == 1st minutes
#grp 3 == 1st AM|PM

#grp 4 == 2nd hour
#grp 5 == 2nd minutes
#grp 6 == 2nd AM|PM

def convert(s):
    if matches := re.search(r'^(\d+):?(\d+)? (PM|AM) to (\d+):?(\d+)? (PM|AM)$', s):


        if matches.group(3) == "PM":
            if int(matches.group(1)) > 12 or int(matches.group(4)) > 12:
                raise ValueError()
            if matches.group(2) != None and matches.group(5) != None:
                if int(matches.group(2)) >= 60 or int(matches.group(5)) >= 60:
                    raise ValueError()
                if int(matches.group(4)) < 10:
                    return f'{int(matches.group(1)) + 12}:{matches.group(2)} to 0{matches.group(4)}:{matches.group(5)}'
                return f'{int(matches.group(1)) + 12}:{matches.group(2)} to {matches.group(4)}:{matches.group(5)}'
            elif matches.group(2) == None and matches.group(5) != None:
                if int(matches.group(4)) < 10:
                    return f'{int(matches.group(1)) + 12}:00 to 0{matches.group(4)}:{matches.group(5)}'
                return f'{int(matches.group(1)) + 12}:00 to {matches.group(4)}:{matches.group(5)}'
            else:
                if int(matches.group(4)) < 10:
                    return f'{int(matches.group(1)) + 12}:00 to 0{matches.group(4)}:00'
                return f'{int(matches.group(1)) + 12}:00 to {matches.group(4)}:00'

        elif matches.group(6) == "PM":
            if int(matches.group(1)) > 12 or int(matches.group(4)) > 12:
                raise ValueError()
            if matches.group(2) != None and matches.group(5) != None:
                if int(matches.group(2)) >= 60 or int(matches.group(5)) >= 60:
                    raise ValueError()
                if int(matches.group(1)) < 10:
                    return f'0{matches.group(1)}:{matches.group(2)} to {int(matches.group(4)) + 12}:{matches.group(5)}'
                return f'{matches.group(1)}:{matches.group(2)} to {int(matches.group(4)) + 12}:{matches.group(5)}'
            elif matches.group(2) == None and matches.group(5) != None:
                if int(matches.group(1)) <10:
                    return f'0{matches.group(1)}:00 to {int(matches.group(4)) + 12}:{matches.group(5)}'
                return f'{matches.group(1)}:00 to {int(matches.group(4)) + 12}:{matches.group(5)}'
            else:
                if int(matches.group(1)) < 10:
                    return f'0{matches.group(1)}:00 to {int(matches.group(4)) + 12}:00'
                return f'{matches.group(1)}:00 to {int(matches.group(4)) + 12}:00'

        elif matches.group(3) and matches.group(6) == "AM":
            if int(matches.group(1)) > 12 or int(matches.group(4)) > 12:
                raise ValueError()
            if matches.group(2) != None and matches.group(5) != None:
                if int(matches.group(2)) >= 60 or int(matches.group(5)) >= 60:
                    raise ValueError()
                return f'{matches.group(1)}:{matches.group(2)} to {matches.group(4)}:{matches.group(5)}'
            elif matches.group(2) == None and matches.group(5) != None:
                return f'{matches.group(1)}:00 to {matches.group(4)}:{matches.group(5)}'
            else:
                return f'{matches.group(1)}:00 to {matches.group(4)}:00'

        elif matches.group(3) and matches.group(6) == "PM":
            if int(matches.group(1)) > 12 or int(matches.group(4)) > 12:
                raise ValueError()
            if matches.group(2) != None and matches.group(5) != None:
                if int(matches.group(2)) >= 60 or int(matches.group(5)) >= 60:
                    raise ValueError()
                return f'{int(matches.group(1)) + 12}:{matches.group(2)} to {int(matches.group(4)) + 12}:{matches.group(5)}'
            elif matches.group(2) == None and matches.group(5) != None:
                return f'{int(matches.group(1)) + 12}:00 to {int(matches.group(4)) + 12}:{matches.group(5)}'
            else:
                return f'{int(matches.group(1)) + 12}:00 to {int(matches.group(4)) + 12}:00'



    else:
        raise ValueError()


if __name__ == "__main__":
    main()