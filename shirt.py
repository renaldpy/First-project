import sys
from PIL import ImageOps, Image
import os

def main():
    check()
    check_ext()
    if check() == True and check_ext() == True:
        paste(sys.argv[1],sys.argv[2])




def check():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    elif not os.path.isfile(sys.argv[1]):
        sys.exit(f"Input does not exist")
    else:
        return False


def check_ext():
    valid_ext = ["jpg", "jpeg", "png", ]
    in_root, in_ext = sys.argv[1].split(".")
    out_root, out_ext = sys.argv[2].split(".")

    #check valid input
    if in_ext.lower() not in valid_ext:
        sys.exit('Invalid input')

    #check valid output
    elif out_ext.lower() not in valid_ext:
        sys.exit('Invalid output')
        # check input and output have same extensions
    elif in_ext.lower() != out_ext.lower():
        sys.exit('Input and output have different extensions')
    else:
        return True



def paste(inp,out):
    shirt = Image.open('shirt.png')
    photo = Image.open(inp)

    # get size of shirt.png
    a, b = shirt.size
    photo = ImageOps.fit(photo, (a, b))
    # overlay shirt on mupper
    photo.paste(shirt, shirt)
    # save image
    photo.save(out)


if __name__ == "__main__":
    main()


