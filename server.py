# server.py

import socket
import threading
from encryption import decrypt_message, encrypt_message

UDP_IP = "0.0.0.0"
UDP_PORT = 5005

THRESHOLDS = {
    "CPU": 80,
    "MEM": 85,
    "DISK": 90
}


def handle_client(data, addr, sock):

    try:
        print("\nEncrypted packet:", data)

        message = decrypt_message(data)

        print(f"[{addr}] Decrypted:", message)

        parts = message.split("|")

        node = parts[0]

        metrics = {}

        for item in parts[1:]:
            key, value = item.split(":")
            metrics[key] = int(value)

        alert = False
        alert_msg = ""

        for key in metrics:

            if key in THRESHOLDS and metrics[key] > THRESHOLDS[key]:

                alert = True
                alert_msg += f"{key}:{metrics[key]}% "

        if alert:

            response = f"SERVER_ALERT: {node} exceeded -> {alert_msg}"

            print("⚠ ALERT:", response)

        else:

            response = "SERVER_STATUS: metrics normal"

        encrypted_response = encrypt_message(response)

        sock.sendto(encrypted_response, addr)

    except Exception as e:

        print("Error:", e)


def start_server():

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    sock.bind((UDP_IP, UDP_PORT))

    print(f"\nMonitoring Server started on {UDP_IP}:{UDP_PORT}")

    while True:

        data, addr = sock.recvfrom(4096)

        thread = threading.Thread(target=handle_client, args=(data, addr, sock))

        thread.start()


if __name__ == "__main__":
    start_server()
