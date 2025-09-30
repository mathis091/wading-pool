def pgcd(a,b):
    while b != 0:
        a, b = b, a % b
    return a

def ppcm(a,b):
    return a * b // pgcd(a,b)

def calcul(n):
    resultat = 1
    for i in range(1, n+1):
         resultat = ppcm(resultat , i)
    return resultat

print(calcul(20))
print("")
print(calcul(200))
print("")
print(calcul(2000))