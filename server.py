import sys
import subprocess
import fcntl
import time
subprocess.run([sys.executable, "initiate.py"], check=True)
file = "/home/vboxuser/pyscripts/new_pipe.txt"
print("сервер запущен")
last_read_pos = 0
clear_delete_flag=None
if len(sys.argv) > 1:
    clear_delete_flag = sys.argv[1]
try: 
    while True:
        with open(file, 'r') as f:
            fcntl.flock(f, fcntl.LOCK_SH) 
            f.seek(last_read_pos)
            new_lines = f.readlines()
            last_read_pos = f.tell()
            fcntl.flock(f, fcntl.LOCK_UN)

        for line in new_lines:
            line = line.strip()
            if line.startswith("REQ:"): #REQ:123123:йцуйцрал 
                parts = line.split(":", 2) 
                client_id = parts[1]
                message = parts[2]
                
                print(f"сервер получил запрос от {client_id}, сообщение - {message}")
                
                if message.lower() == "ping":
                    response = "pong"
                else:
                    response = "error"
            
                with open(file, 'a') as f:
                    fcntl.flock(f, fcntl.LOCK_EX)

                    print(f"Сервер отправил сообщение клиенту {client_id} - {response}")
                    f.write(f"RESP:{client_id}:{response}\n")
                    f.flush()
                    fcntl.flock(f, fcntl.LOCK_UN)

        time.sleep(0.25)
except KeyboardInterrupt:
    print("\nостановка сервера")
finally:
    if clear_delete_flag == "1":
        print("удаление файла дескриптора")
        subprocess.run([sys.executable, "delete.py"], check=True)
    if clear_delete_flag == "2":
        print("очистка файла дескриптора")
        subprocess.run([sys.executable, "clear.py"], check=True)
		
