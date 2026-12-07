import random
import fcntl
import time
import os

client_id = str(random.randint(1000, 9999)) 
file = os.path.join(os.getcwd(), "new_pipe.txt")
print(f"создан юзер с ID={client_id}")
fd = os.open(file, os.O_RDWR)
try:
    while True:
        print("введите сообщение - ", end='')
        message = input()
        mes = f"REQ:{client_id}:{message}\n".encode('utf-8')
        fcntl.flock(fd, fcntl.LOCK_EX)
        os.lseek(fd, 0, os.SEEK_END)
        os.write(fd, mes)
        os.fsync(fd)
        last_pos = os.lseek(fd, 0, os.SEEK_CUR)
        fcntl.flock(fd, fcntl.LOCK_UN)
        
        
        
        response = None
        while response is None:
            
            fcntl.flock(fd, fcntl.LOCK_SH)
            os.lseek(fd, last_pos, os.SEEK_SET)
            new_data = os.read(fd, 4096)
            last_pos = os.lseek(fd, 0, os.SEEK_CUR)
            fcntl.flock(fd, fcntl.LOCK_UN)
            
            if new_data:
                for line in new_data.decode('utf-8').strip().split('\n'):
                    if line.startswith(f"RESP:{client_id}:"):
                        response = line.split(":", 2)[2]
                        break
            
            if response is None:
                time.sleep(0.25)

        print(f"клиент {client_id} получил ответ от сервера: {response}")
        
        if response != "pong":
            raise ValueError(f"сервер ответил - '{response}' вместо 'pong'")
        
        print(f"клиент {client_id}: всё ок, продолжаем работу")
        response = None
        time.sleep(0.5)
except Exception as e:
    print(f"клиент {client_id} - ОШИБКА: {e}")
    print(f"клиент {client_id} завершает работу")
finally:
    os.close(fd)