import os

file = os.path.join(os.getcwd(), "new_pipe.txt")

try:
    flags = os.O_CREAT | os.O_EXCL
    fd = os.open('new_pipe.txt', flags)
    os.close(fd)
    print(f"создан файл по пути {file}")
except FileExistsError:
    print(f"файл по пути {file} уже создан")
