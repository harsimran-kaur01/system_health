# encryption.py

from cryptography.fernet import Fernet

# Shared key (must be same for client and server)
KEY = b'2Pq1JYv7j0rVqC3v1cPz7S0Jc8gqzYq1p8F3n6mX8lE='

cipher = Fernet(KEY)

def encrypt_message(message):
    return cipher.encrypt(message.encode())

def decrypt_message(encrypted):
    return cipher.decrypt(encrypted).decode()
