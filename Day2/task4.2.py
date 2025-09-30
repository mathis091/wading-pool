iterations = 1000000
fraction = 0.0

for i in range(2*iterations -1, 0, -2):
    fraction = (i * i) / (6 + fraction)
    # print(fraction)

pi = 3 + fraction
print(format(pi,'.6f'))