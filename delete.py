import os
file = os.path.join(os.getcwd(), "new_pipe.txt")
try:
    os.remove(file)
    print(f"удален файл дескриптор по пути {file}")
except Exception as e:
    print(f"получена ошибка {e}")