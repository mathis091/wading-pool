n = int(input("Entrez un nombre: "))

for k in range(2, n // 2 + 1):
    print(k)
    multiples = []

    for i in range(1, n // k + 1):
        produit = k * i
        if produit < n:
            multiples.append(produit)

    multiples.sort(reverse=True)
    print(multiples)
