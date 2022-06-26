file = str(input("Enter file name"))
if file.endswith(".gif"):
    print("image/gif")
elif file.endswith(".jpeg"):
    print("image/jpeg")
elif file.endswith(".jpg"):
    print("image/jpg")
elif file.endswith(".png"):
    print("image/png")
elif file.endswith(".pdf"):
    print("application/pdf")
elif file.endswith(".txt"):
    print("application/txt")
else:
    print("application/zip")


