def create_file():
    try:
        with open("/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/toto.txt", "w") as f:
            f.write("")
    except FileNotFoundError:
        print("Le chemin n'est pas trouvé / n'existe pas")
    except PermissionError:
        print("Erreur de permission, impossible de creer le ou les fichier")

create_file()