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
# Функция чтения записей из файла
def load_passwords():
    passwords = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split("\t")
                if len(data) == 3:
                    passwords.append((data[0], data[1], data[2]))
    except FileNotFoundError:
        pass
    return passwords
