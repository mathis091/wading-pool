def count_lines(file):
    try:
        with open(file) as f:
            content = f.readlines()
            if not content:
                print("le fichier est vide")
            else:
                print(len(content))
    except FileNotFoundError:
        print("Le fichier n'est pas trouvé / n'existe pas")
    except PermissionError:
        print("Erreur de permission, impossible de lire le fichier")
    

count_lines("/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/zen.txt")