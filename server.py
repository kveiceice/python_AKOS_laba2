import sys
import subprocess
import fcntl
import time
import os
subprocess.run([sys.executable, "initiate.py"], check=True)
file = os.path.join(os.getcwd(), "new_pipe.txt")
print("сервер запущен")
last_read_pos = 0
clear_delete_flag=None
if len(sys.argv) > 1:
    clear_delete_flag = sys.argv[1]

fd = os.open(file, os.O_RDWR)
try: 
    while True:
        
        fcntl.flock(fd, fcntl.LOCK_SH) 
        os.lseek(fd, last_read_pos, os.SEEK_SET)
        new_lines = os.read(fd, 4096)
        last_read_pos = os.lseek(fd, 0, os.SEEK_CUR)
        fcntl.flock(fd, fcntl.LOCK_UN)

        if new_lines:
            lines = new_lines.decode('utf-8').strip().split("\n")
            for line in lines:
                line = line.strip()
                if line.startswith("REQ:"):
                    parts = line.split(":", 2) 
                    client_id = parts[1]
                    message = parts[2]
                    
                    print(f"сервер получил запрос от {client_id}, сообщение - {message}")
                    
                    if message.lower() == "ping":
                        response = "pong"
                    else:
                        response = "error"
                
                    with open(file, 'a') as f:
                        fcntl.flock(fd, fcntl.LOCK_EX)

                        print(f"Сервер отправил сообщение клиенту {client_id} - {response}")
                        mes = f"RESP:{client_id}:{response}\n".encode('utf-8')
                        os.write(fd, mes)
                        os.fsync(fd)
                        fcntl.flock(fd, fcntl.LOCK_UN)

        time.sleep(0.25)
except KeyboardInterrupt:
    print("\nостановка сервера")
finally:
    os.close(fd)
    if clear_delete_flag == "1":
        print("удаление файла дескриптора")
        subprocess.run([sys.executable, "delete.py"], check=True)
    if clear_delete_flag == "2":
        print("очистка файла дескриптора")
        subprocess.run([sys.executable, "clear.py"], check=True)
		
