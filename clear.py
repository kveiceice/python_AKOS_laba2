import os
file = os.path.join(os.getcwd(), "new_pipe.txt")
fd = os.open(file, os.O_RDWR)
try:
    os.ftruncate(fd, 0)
    os.lseek(fd, 0, os.SEEK_SET)
finally:
    os.close(fd)