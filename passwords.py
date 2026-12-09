import random

FILE_NAME = "passwords.txt"
KEY = 3

# Функция шифрования пароля
def encrypt_text(text):
    result = ""
    for symbol in text:
        result += chr(ord(symbol) + KEY)
    return result

# Функция расшифровки пароля
def decrypt_text(text):
    result = ""
    for symbol in text:
        result += chr(ord(symbol) - KEY)
    return result
