# Задание 1. Деление чисел
# Попроси пользователя ввести два числа и разделить первое на второе.
# Обработай исключение деления на ноль (ZeroDivisionError) и выведи понятное сообщение.

try:
    num1 = int(input("Введите первое число:"))
    num2 = int(input("Введите второе число:"))
    result = num1 / num2
    print(result)
except ZeroDivisionError:
    print("Деление на ноль невозможно")
except ValueError:
    print("Введи корректное число")


# Задание 2. Преобразование строки в число
# Попроси пользователя ввести число.
# Преобразуй введённое значение в int.
# Если пользователь ввёл не число, обработай исключение ValueError и выведи сообщение об ошибке.

try:
    num1 = input('Enter a number: ')
    num1 = int(num1)
    print(f"Введенное число: {num1}")
except ValueError:
    print("Пользователь ввел не число")


# Задание 3. Чтение файла
# Попробуй открыть файл data.txt для чтения.
# Если файла нет, обработай исключение FileNotFoundError и выведи сообщение “Файл не найден”.

try:
    with open("data.txt", "r") as file:
        content = file.read()
        print("Данные файла:",content)
except FileNotFoundError:
    print("Файл не найден")


# Задание 4. Индекс списка
# Создай список из 5 элементов.
# Попроси пользователя ввести индекс для доступа к элементу.
# Обработай исключение IndexError, если индекс выходит за пределы списка.

try:
    list1 = ["1", "2", "3", "4", "5"]
    user_index = int(input("Please enter your index: "))
    print(list1[user_index])
except IndexError:
    print("Индекс выходит за пределы списка")


# Задание 5. Математические операции
# Попроси ввести два числа и операцию (+, -, *, /).
# Обработай:
# деление на ноль,
# неверный ввод числа,
# неизвестную операцию.

try:
    num1 = float(input("Первое число: "))
    num2 = float(input("Второе число: "))
    operation = input("Выбери операцию (+, -, *, /): ")

    if operation == "+":
        print("Результат:", num1 + num2)
    elif operation == "-":
        print("Результат:", num1 - num2)
    elif operation == "*":
        print("Результат:", num1 * num2)
    elif operation == "/":
        try:
            print("Результат:", num1 / num2)
        except ZeroDivisionError:
            print("Ошибка: деление на ноль")
    else:
        print("Неизвестная операция")

except ValueError:
    print("Неверный ввод числа")

# Задание 6. Конвертация в float
# Попроси ввести строку с числом с плавающей запятой.
# Обработай ValueError, если ввод некорректный, и попроси пользователя ввести снова (цикл while).


while True:
    user_input = input("Введите число с плавающей запятой: ")
    try:
        num = float(user_input)
        print("Вы ввели число:", num)
        break
    except ValueError:
        print("Некорректный ввод. Пожалуйста, введите число снова.")

# Задание 7. Словарь и ключ
# Создай словарь с 3 ключами.
# Попроси пользователя ввести ключ для доступа.
# Обработай KeyError, если ключа нет в словаре.


my_dict = {
    "Имя": "Никита",
    "Возвраст": 25,
    "Город": "Белореченск"
}


user_key = input("Введите ключ для доступа к словарю: ")

try:
    value = my_dict[user_key]
    print("Значение для ключа", user_key, ":", value)
except KeyError:
    print("Такого ключа нет в словаре")

# Задание 8. Деление внутри функции
# Напиши функцию safe_divide(a, b), которая делит a на b.
# Обработай возможные ошибки и возвращай либо результат, либо строку с объяснением ошибки.

def safe_divide(a, b):
    try:

        result = a / b
        return result
    except ZeroDivisionError:
        return "Ошибка: деление на ноль"
    except TypeError:
        return "Ошибка: оба аргумента должны быть числами"
print(safe_divide(10, 0))

# Задание 9. Работа с файлом и числом
# Попроси пользователя ввести имя файла и число.
# Попробуй открыть файл и прочитать число из него.
# Обработай ошибки FileNotFoundError и ValueError.


filename = input("Введите имя файла: ")
user_number = input("Введите число: ")

try:
    user_number = float(user_number)
except ValueError:
    print("Ошибка: введено не число")
    exit()

try:
    with open(filename, "r") as file:
        file_content = file.read().strip()
        file_number = float(file_content)
        print("Число из файла:", file_number)
except FileNotFoundError:
    print("Ошибка: файл не найден")
except ValueError:
    print("Ошибка: в файле не число")

# Задание 10. Обработка нескольких исключений
# Напиши программу, которая:
# Просит ввести число,
# Делит 100 на это число,
# Преобразует результат в int.
# Обработай исключения:
# ZeroDivisionError
# ValueError
# Выведи понятные сообщения для каждого случая.

try:
    user_input = input("Введите число: ")
    num = float(user_input)
    result = 100 / num
    result_int = int(result)
    print("Результат:", result_int)
except ValueError:
    print("Ошибка: введено не число")
except ZeroDivisionError:
    print("Ошибка: деление на ноль невозможно")
