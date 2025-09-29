iterations = 1000000
pi = 0
denominateur = 1
sign = 1

for i in range(iterations):
    pi += 4 * sign * (1 / denominateur)
    denominateur += 2
    sign *= -1

print(format(pi, ".6f"))