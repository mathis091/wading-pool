def my_count(start=0, stop=None, step=1):
    if stop < start:
        return "Le stop doit etre supérieur au start"
    if stop is None:
        stop = start
        start = 0
    try:
        for i in range(start, stop, step):
            print(i)
    except TypeError:
        print("Les arguments doivent etre des nombres")
    except ValueError:
        print("L'argument step ne doit pas etre egal a 0")

my_count(50, 40)