things = {}
while True:
    try:
        item = str(input(""))
        print(item in list(things))
        if item in list(things):
            things[item] = things[item] + 1
        else:
            things[item] = 1
    except EOFError:
        break



for x,y in things.items():
    print(y,str(x).upper(), print())