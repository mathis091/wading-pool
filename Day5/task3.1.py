name = input("Veuillez entrer votre nom: ")
name = name.lower()

guests = ["alex", "trump", "aziz"]

if name in guests:
    print("Welcome in!")
else:
    print("Get lost!")