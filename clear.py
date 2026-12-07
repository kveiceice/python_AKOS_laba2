import os
file = os.path.join(os.getcwd(), "new_pipe.txt")
fd = os.open(file, os.O_RDWR)
try:
    os.ftruncate(fd, 0)
finally:
    os.close(fd)