nombre = 123456789 * 987654321
somme = 0

for chiffre in str(nombre):
    somme += int(chiffre)

print(somme)