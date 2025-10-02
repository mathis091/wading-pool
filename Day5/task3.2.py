liste = ['a', 2, 'a', 2, 'A']
n_liste = []

for i in liste:
    if i not in n_liste:
        n_liste.append(i)

print(n_liste)