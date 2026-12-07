import os

file = os.path.join(os.getcwd(), "new_pipe.txt")

if not os.path.exists(file):
    flags = os.O_CREAT
    fd = os.open('new_pipe.txt', flags)
    os.close(fd)
else:
    print(f"файл по пути {file} уже создан")
