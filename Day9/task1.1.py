def my_sum(*n):
    result = 0
    try:
        for i in n:
            result += i
        return result
    except TypeError:
        raise ValueError("Tout les arguments doivent etre des nombres")

my_sum(1,2,3, "toto")