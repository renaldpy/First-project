things = {}
while True:
    try:
        item = str(input(""))
        if item in list(things):
            things[item] = things[item] + 1
        else:
            things[item] = 1
    except EOFError:
        break

sort_keys = things.items()
new_items = sorted(sort_keys)

for x,y in new_items:
    print(y,str(x).upper())
