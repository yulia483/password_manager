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
# Функция генерации случайного пароля
def generate_password(length):
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    password = ""
    for i in range(length):
        password += random.choice(characters)
    return password
