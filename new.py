from datetime import datetime
import json
import os

def log_action(func):
    def wrapper():
        now = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

        with open("system.log", "a", encoding="utf-8") as f:
            f.write(f"[{now}] Запуск: {func.__name__}\n")

        func()

    return wrapper


def input_number(prompt, min_val, max_val):
    while True:
        number = input(prompt)

        if number.isdigit():
            number = int(number)

            if number >= min_val and number <= max_val:
                return number

        print("Ошибка! Попробуйте ещё раз.")