import os

file = "/home/vboxuser/pyscripts/new_pipe.txt"

if not os.path.exists(file):
    open(file, 'w').close()
    print(f"создан файл по пути {file}")
else:
    print(f"файл по пути {file} уже создан")
