import string

def fun1(s, n):
    if len(s) >= n:
        return True
    else:
        return False
    
def fun2(s, n):
    special = [ch for ch in s if ch in string.punctuation]
    if len(special) >= n:
        return True
    else:
        return False
    
def fun3(s, n):
    digits = [ch for ch in s if ch.isdigit()]
    if len(digits) >= n:
        return True
    else:
        return False

def passcheck(meth, lenght, passw):
    return(meth(passw, lenght))


   
print(passcheck(fun1, 16 , "mysecretpassword"))
print(passcheck(fun2, 3, "!:/"))
print(passcheck(fun3, 1, "9"))