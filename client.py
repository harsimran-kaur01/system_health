# client.py

import socket
import psutil
import time
import uuid
import socket as s

from encryption import encrypt_message, decrypt_message


SERVER_IP = "127.0.0.1"
SERVER_PORT = 5005

NODE_ID = s.gethostname() + "-" + str(uuid.uuid4())[:4]

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

sock.settimeout(3)


def collect_metrics():

    cpu = int(psutil.cpu_percent())

    mem = int(psutil.virtual_memory().percent)

    disk = int(psutil.disk_usage('/').percent)

    return f"{NODE_ID}|CPU:{cpu}|MEM:{mem}|DISK:{disk}"


while True:

    try:

        message = collect_metrics()

        encrypted = encrypt_message(message)

        sock.sendto(encrypted, (SERVER_IP, SERVER_PORT))

        print("Sent metrics:", message)

        data, addr = sock.recvfrom(4096)

        response = decrypt_message(data)

        print("Server response:", response)

    except socket.timeout:

        print("Server not responding")

    except Exception as e:

        print("Error:", e)

    time.sleep(5)
