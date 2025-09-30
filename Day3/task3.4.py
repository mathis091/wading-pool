string = input("Entrer une phrase: ")
phrase = string.split(" ")
list = []

for mot in phrase:
    list.append(mot[0])

resultat = "".join(list)
print(resultat)