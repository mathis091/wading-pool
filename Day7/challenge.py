import time

start = time.perf_counter()

pow(42, 84)
pow(42, 168)

end = time.perf_counter()
temps = end - start

print(temps)