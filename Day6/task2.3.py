l1 = [True, True]
l2 = [False, False]
l3 = [True, False]
l4 = [False, True]

for i in [l1, l2, l3, l4]:
    if i[0] and i[1]:
        print("Les 2 valeures sont True")
    elif i[0] == True or i[1] == True:
        print("Une valeure sur 2 est True")
    else:
        print("Les 2 valeures ne sont pas True")