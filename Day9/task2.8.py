def longest():
    try:
        with open('/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/zen.txt') as f:
            content = (f.read())
            if not content:
                print("le fichier est vide")
            else:
                x = content.split()
                print(max(x, key=len))
    except FileNotFoundError:
        print("Le fichier n'est pas trouvé / n'existe pas")
    except PermissionError:
        print("Erreur de permission, impossible de lire le fichier")
    

longest()