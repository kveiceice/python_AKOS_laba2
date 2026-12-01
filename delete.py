import os
file = "/home/vboxuser/pyscripts/new_pipe.txt"
try:
    os.remove(file)
    print(f"удален файл дескриптор по пути {file}")
except Exception as e:
    print(f"получена ошибка {e}")