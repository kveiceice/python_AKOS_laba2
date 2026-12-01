import random
import fcntl
import time
import os

client_id = str(random.randint(1000, 9999)) 
file = "/home/vboxuser/pyscripts/new_pipe.txt"
print(f"создан юзер с ID={client_id}")
while True:
    print("введите сообщение - ", end='')
    message = input()
    try:
        with open(file, 'a') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.write(f"REQ:{client_id}:{message}\n")
            f.flush()
            fcntl.flock(f, fcntl.LOCK_UN)
        
        last_pos = os.path.getsize(file)
        
        response = None
        while response is None:
            with open(file, 'r') as f:
                fcntl.flock(f, fcntl.LOCK_SH)
                f.seek(last_pos)
                new_data = f.read()
                last_pos = f.tell()
                fcntl.flock(f, fcntl.LOCK_UN)
            
            if new_data:
                for line in new_data.strip().split('\n'):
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
        break