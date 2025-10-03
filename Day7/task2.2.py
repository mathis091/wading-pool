import string

c = input("Entrez une chaine de caracteres:")

d = "".join(ch.lower() for ch in c if ch.isalnum())

def check(userinput):
    if len(userinput) <= 1:
        return True
    if userinput[0] != userinput[-1]:
        return False
    else:
        return check(userinput[1:-1])


if check(d):
    print("ceci est un palindrome")
else:
    print("ce n'est pas un palindrome")