Ans = str(input("What is the Answer to the Great Question of Life, the Universe, and Everything?"))
Ans = Ans.lower().strip()
if Ans == "42" or Ans == "forty two" or Ans == "forty-two":
    print("Yes")
else:
    print("No")
