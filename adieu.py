import inflect
p = inflect.engine()
name = []
new_name = []
while True:
    try:
        inp = str(input())
        name.append(inp)
        new_name = p.join(name)
    except EOFError:
        break


print('Adieu, adieu, to',new_name)
