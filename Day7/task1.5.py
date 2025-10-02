def bread():
    print("<//////////>")
def lettuce():
    print("~~~~~~~~~~~~")
def tomato():
    print("O O O O O O")
def ham():
    print("============")

def burger():
    bread()
    lettuce()
    tomato()
    ham()
    ham()
    bread()
    print("")

def veg_burger():
    bread()
    lettuce()
    lettuce()
    tomato()
    bread()
    print("")

def make_burger(n, type="burger"):
    if isinstance(n, int) and n > 0: 
        for i in range(n):
            if type == "veg":
                veg_burger()
            else:
                burger()
    else:
        print("I can't do this!")

make_burger(2, "veg")