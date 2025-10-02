types = {
    "Electric": [],
    "Grass": [],
    "Fire": []
}

types["Electric"] = ["Pikachu"]
types["Grass"] = ["Bulbasaur", "Leafeon", "Scovillain"]
types["Fire"] = ["Charmander", "Scovillain"]

for type, name in types.items():
    if "Pikachu" in name:
        print(type)