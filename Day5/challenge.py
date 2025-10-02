import numpy
import time

start = time.time()

liste = numpy.random.randint(0,1000000, size=1000000)
liste.sort()

print(f"{time.time() - start} secondes")