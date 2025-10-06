def rewrite():
    try:
        with open('/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/zen.txt') as f:
            content = (f.read())
        with open("/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/toto.txt", "w") as f:
            f.write(content)
        if not content:
                print("le fichier source est vide")
    except FileNotFoundError:
        print("Le ou les fichier n'est pas trouvé / n'existe pas")
    except PermissionError:
        print("Erreur de permission, impossible de lire le ou les fichier")

rewrite()