def my_count(start=0, stop=None):
    if stop is None:
        stop = start
        start = 0
    
    for i in range(start, stop):
        print(i)

my_count(10, 20)