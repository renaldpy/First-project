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

print(name)
print(new_name)
print('adieu, adieu, to',new_name)
