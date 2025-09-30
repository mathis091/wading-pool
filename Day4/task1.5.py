integer = input("Entrez un chiffre entier: ")
if integer == "42":
    print("a")
if int(integer) <= int(21):
    print("b")
if int(integer) % 2 == 0:
    print("c")
if int(integer) / 2 < 21:
    print("d")
if int(integer) % 2 != 0 or integer >= "45":
    print("e")
else:
    print("f")