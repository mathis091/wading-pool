first_names = ["Jackie ", "Chuck", "Arnold", "Sylvester"]
last_names = ["Stallone ", "Schwarzenegger", "Norris", "Chan"]
magic = [*zip(first_names, last_names[::-1])]

print(magic[0])
print(magic[1][0])
print(magic[1][1])

# on zip la premiere liste avec la seconde qui est inversée
# la petite etoile sert a convertir lobjet de type zip en
# liste, puis ensuite on print l'index 0 de la liste zipée
# puis ensuite print l'index 0 de l'index 1 puis enfin
# l'index 1 de l'index 1 car zip retourne une liste de tuples
# qui sont les paires que le zip fait exemple ('Jackie','Chan')