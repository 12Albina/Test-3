import tkinter as tk

from tkinter import StringVar, OptionMenu



# Шаг 1. Создание окна приложения

window = tk.Tkgit()

window.title("Герой и питомец")

window.geometry("400x300")



# Шаг 2. Добавление меток и полей ввода для имени героя

hero_label = tk.Label(window, text="Имя героя:")

hero_label.pack(pady=5)



hero_entry = tk.Entry(window, width=30)

hero_entry.pack(pady=5)



# Метка и поле ввода для имени питомца

pet_label = tk.Label(window, text="Имя питомца:")

pet_label.pack(pady=5)



pet_entry = tk.Entry(window, width=30)

pet_entry.pack(pady=5)



# Шаг 8 (по желанию). Выпадающий список с типом питомца

pet_type = StringVar(value="Выберите питомца")

options = ["Кот", "Пёс", "Попугай", "Черепаха"]

pet_menu_label = tk.Label(window, text="Тип питомца:")

pet_menu_label.pack(pady=5)



pet_menu = OptionMenu(window, pet_type, *options)

pet_menu.pack(pady=5)



# Шаг 5. Метка для вывода результата (изначально пустая, синего цвета)

result_label = tk.Label(window, text="", fg="blue", wraplength=350, justify="center")

result_label.pack(pady=10)



# Шаг 3. Функция для обработки ввода

def show_info():

    hero_name = hero_entry.get().strip()

    pet_name = pet_entry.get().strip()

    selected_pet_type = pet_type.get()



    # Проверка, заполнены ли все поля

    if hero_name and pet_name and selected_pet_type != "Выберите питомца":

        result_text = f"Герой: {hero_name}\nПитомец: {pet_name}, {selected_pet_type}"

        result_label.config(text=result_text)

    else:

        result_label.config(text="Ошибка: заполните все поля.")



# Шаг 4. Добавление кнопки

info_button = tk.Button(window, text="Показать информацию", command=show_info)

info_button.pack(pady=10)



# Шаг 6. Запуск главного цикла

window.mainloop()