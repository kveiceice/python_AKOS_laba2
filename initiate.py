import os

file = os.path.join(os.getcwd(), "new_pipe.txt")

if not os.path.exists(file):
    flags = os.O_CREAT | os.O_WRONLY
    mode = 0o644
    fd = os.open('new_pipe.txt', flags, mode)
    os.close(fd)
else:
    print(f"файл по пути {file} уже создан")
