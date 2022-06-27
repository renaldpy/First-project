cam_case = str(input("Camel case: ")).strip()
for s in cam_case:
    if s.isupper():
        print("_", end = "")
    print(s.lower(), end = "")