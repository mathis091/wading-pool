def write():
    try:
        with open("/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/toto.txt", "a") as f:
            f.write("I'm a new line")
    except FileNotFoundError:
        print("Le ou les fichier n'est pas trouvé / n'existe pas")
    except PermissionError:
        print("Erreur de permission, impossible de lire le ou les fichier")
write()