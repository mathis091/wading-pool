name = input("Veuillez entrer votre nom: ")

meeting = [
    ["Monday" , "3:30 PM" , "Joe" , "Sam"],
    ["Monday" , "4:30 PM" , "Bob" , "Alice"],
    ["Tuesday" , "3:30 PM" , "Joe" , "Bob" , "Alice" , "Sam"],
    ["Tuesday" , "9:30 AM" , "Joe" , "Bob "]
]

for day, time, *people in meeting:
    if name in people:
        print(f"{name} a une réunion le {day} à {time}")
