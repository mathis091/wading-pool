def read_line():
    try:
        with open('/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/zen.txt') as f:
            content = (f.readlines())
            if not content:
                print("le fichier est vide")
            else:
                for i in content:
                    print(i.strip())
    except FileNotFoundError:
        print("Le fichier n'est pas trouvé / n'existe pas")
    except PermissionError:
        print("Erreur de permission, impossible de lire le fichier")
    

read_line()