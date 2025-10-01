integer, string = int(input("Entrez un chiffre entier: ")), input("Entrez une chaine de caractère: ")
Vowel = ["a","e","i","o","u","y"]

if integer == 0:
    pass
elif any (v in string.lower() for v in Vowel):
    print(integer)
elif integer >= 42:
    print(integer)
else:
    print(string)
