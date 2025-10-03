import string

def funA(s: str, n: int):
    if len(s) >= n:
        return True
    else:
        return False
    
def funB(s: str, n: int):
    special = [ch for ch in s if ch in string.punctuation]
    if len(special) >= n:
        return True
    else:
        return False
    
def funC(s: str, n: int):
    digits = [ch for ch in s if ch.isdigit()]
    if len(digits) >= n:
        return True
    else:
        return False
    
print(funA("zaza", 4))
print(funB("!!!!", 5))
print(funC("za9999", 4))