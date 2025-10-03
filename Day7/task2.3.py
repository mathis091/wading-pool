import os

def list_files(path):
    for i in os.listdir(path):
        full_path = os.path.join(path, i)
        print(full_path)
        if os.path.isdir(full_path):
            list_files(full_path)
        else:
            print(full_path)

list_files("/home/admin/Documents")