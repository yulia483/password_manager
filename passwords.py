import random

FILE_NAME = "passwords.txt"
LOGIN_KEY = 5    
PASSWORD_KEY = 3


# Функция шифрования пароля
def encrypt_text(text, key):
    result = ""
    for symbol in text:
        result += chr(ord(symbol) + key)
    return result

# Функция расшифровки пароля
def decrypt_text(text, key):
    result = ""
    for symbol in text:
        result += chr(ord(symbol) - key)
    return result

# Функция генерации случайного пароля
def generate_password(length):
    characters = (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    )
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
    except OSError:
        print("Ошибка при чтении файла!")
    return passwords

# Функция сохранения пароля
def save_password(site, login, password):
    passwords = load_passwords()
    for old_site, old_login, old_password in passwords:
        if old_site.lower() == site.lower():
            print("Ошибка! Такая запись сайта уже существует.")
            return
    encrypted_login = encrypt_text(login, LOGIN_KEY)
    encrypted_password = encrypt_text(password, PASSWORD_KEY)
    try:
        with open(FILE_NAME, "a", encoding="utf-8") as file:
            file.write(site + "\t" + encrypted_login + "\t" + encrypted_password + "\n")
        print("Запись успешно сохранена!")
    except OSError:
        print("Ошибка при записи в файл!")

# Функция просмотра всех записей
def show_passwords():
    passwords = load_passwords()
    if len(passwords) == 0:
        print("Сохранённых записей нет.")
        return
    print("\nСохранённые пароли:")
    print(f"{'№':<5} {'Сайт':<20} {'Логин':<20} {'Пароль'}")
    print("-" * 65)
    for i in range(len(passwords)):
        site, encrypted_login, encrypted_password = passwords[i]
        login = decrypt_text(encrypted_login, LOGIN_KEY)
        print(f"{i + 1:<5} {site:<20} {(login):<20} ********")
        
# Функция показа пароля по номеру
def show_password_by_number():
    passwords = load_passwords()
    if len(passwords) == 0:
        print("Записей нет.")
        return
    show_passwords()
    number = input("Введите номер записи: ")
    if not number.isdigit():
        print("Ошибка! Нужно ввести число.")
        return
    number = int(number)
    if number >= 1 and number <= len(passwords):
        site, encrypted_login, encrypted_password = passwords[number - 1]
        login = decrypt_text(encrypted_login, LOGIN_KEY)
        password = decrypt_text(encrypted_password, PASSWORD_KEY)
        print("Сайт:", site)
        print("Логин:", login)
        print("Пароль:", password)
    else:
        print("Записи с таким номером нет.")

# Функция поиска пароля по сайту
def search_password():
    passwords = load_passwords()
    site = input("Введите название сайта: ").lower()
    found = False
    for i in range(len(passwords)):
        current_site, encrypted_login, encrypted_password = passwords[i]
        if site in current_site.lower():
            print("\nНомер:", i + 1)
            print("Сайт:", current_site)
            print("Логин:", decrypt_text(encrypted_login, LOGIN_KEY))
            print("Пароль: ********")
            found = True
    if not found:
        print("Запись не найдена.")

# Функция удаления записи
def delete_password():
    passwords = load_passwords()
    if len(passwords) == 0:
        print("Записей нет.")
        return
    show_passwords()
    number = input("Введите номер записи для удаления: ")
    if not number.isdigit():
        print("Ошибка! Нужно ввести число.")
        return
    number = int(number)
    if number >= 1 and number <= len(passwords):
        passwords.pop(number - 1)
        try:
            with open(FILE_NAME, "w", encoding="utf-8") as file:
                for site, encrypted_login, encrypted_password in passwords:
                    file.write(site + "\t" + encrypted_login + "\t" + encrypted_password + "\n")
            print("Запись успешно удалена!")
        except OSError:
            print("Ошибка при обновлении файла!")
    else:
        print("Записи с таким номером нет.")


# Главная функция программы
def main():
    while True:
        print("\n=== МЕНЕДЖЕР ПАРОЛЕЙ ===")
        print("1. Добавить пароль")
        print("2. Посмотреть все записи")
        print("3. Показать пароль по номеру")
        print("4. Найти пароль по сайту")
        print("5. Удалить запись")
        print("6. Выход")
        choice = input("Выберите действие: ")
        if choice == "1":
            site = input("Введите название: ")
            login = input("Введите логин: ")
            print("\n1. Создать пароль самостоятельно")
            print("2. Сгенерировать случайный пароль")
            password_choice = input("Выберите способ: ")
            if password_choice == "1":
                password = input("Придумайте пароль: ")
                if len(password) < 8 or len(password) > 32:
                    print("Ошибка! Пароль должен содержать от 8 до 32 символов.")
                    continue
            elif password_choice == "2":
                while True:
                    length = input("Введите длину пароля (от 8 до 32): ")
                    if not length.isdigit():
                        print("Ошибка! Нужно ввести число.")
                        continue
                    length = int(length)
                    if length < 8 or length > 32:
                        print("Ошибка! Длина должна быть от 8 до 32.")
                        continue
                    break
                password = generate_password(length)
                print("Ваш случайный пароль:", password)
            else:
                print("Неверный выбор!")
                continue
            save_password(site, login, password)
        elif choice == "2":
            show_passwords()
        elif choice == "3":
            show_password_by_number()
        elif choice == "4":
            search_password()
        elif choice == "5":
            delete_password()
        elif choice == "6":
            print("Программа завершена.")
            break
        else:
            print("Неверный выбор!")
if __name__ == "__main__":
    main()
