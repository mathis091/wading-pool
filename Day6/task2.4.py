l1 = [True, True]
l2 = [False, False]
l3 = [True, False]
l4 = [False, True]

for i in [l1, l2, l3, l4]:
    if i[0] != i[1]:
        print("1 des 2 valeures est true")
    else:
        print("Les 2 valeurs sont identiques")