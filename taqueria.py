Taqueria = {
    "Baja Taco": 4.00,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

print(Taqueria['Taco'])
total = 0

while True:
    try:
        item = input('Item: ').title()
        if item in Taqueria:
            total = Taqueria[item] + total
            print('Total: ','$',"%.2f" % total, sep = "")
    except EOFError:
        break
