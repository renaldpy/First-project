from pyfiglet import Figlet
import sys
import random
figlet = Figlet()

if len(sys.argv[1:]) == 0:
    inp = str(input('Input: '))
    x = random.choice(figlet.getFonts())
    figlet.setFont(font=x)
    print(x)
    print(figlet.renderText(inp))
elif len(sys.argv[1:]) < 2:
    sys.exit("Invalid Usage 1")
elif len(sys.argv[1:]) == 2:
    if '-f' not in sys.argv[1:] or str(sys.argv[2:3]).strip("[']") not in figlet.getFonts():
        sys.exit("Invalid Usage 2")
    inp = str(input('Input: '))
    y = figlet.setFont(font=str(sys.argv[2:3]).strip("[']"))
    print(y)
    print(figlet.renderText(inp))
else:
    sys.exit('EXIT')


