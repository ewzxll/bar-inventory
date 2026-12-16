
import json

# Загружаем продукты из файла
with open("products.json", "r", encoding="utf-8") as file:
    products = json.load(file)


# Показываем продукты
def show_products():
    print("\nСПИСОК ПРОДУКТОВ")

    if not products:
        print("Список продуктов пуст!")
        return

    for product, quantity in products.items():
        print(f"{product}: {quantity:g} кг")

        if quantity <= 5:
            print("ВНИМАНИЕ! Продукт заканчивается!")


# Ищем продукт
def search_product():
    name = input("Введите название продукта для поиска: ").strip()

    if name in products:
        print(f"Найден продукт: {name}")
        print(f"Количество: {products[name]:g} кг")
    else:
        print("Такого продукта нет!")


# Добавляем продукт
def add_product():
    name = input("Введите название продукта: ").strip()

    if not name:
        print("Название не может быть пустым!")
        return

    if name in products:
        print("Такой продукт уже есть!")
        return

    try:
        quantity = float(input("Введите количество в кг: "))

        if quantity <= 0:
            print("Количество должно быть больше нуля!")
            return

        products[name] = quantity
        print("Продукт успешно добавлен!")

    except ValueError:
        print("Ошибка! Введите число.")


# Списываем продукт
def remove_product():
    name = input("Какой продукт списать? ").strip()

    if name not in products:
        print("Такого продукта нет!")
        return

    try:
        amount = float(input("Сколько кг списать? "))

        if amount <= 0:
            print("Количество должно быть больше нуля!")

        elif amount > products[name]:
            print("Недостаточно продукта на складе!")

        else:
            products[name] -= amount
            print("Продукт успешно списан!")

    except ValueError:
        print("Ошибка! Введите число.")


# Удаляем продукт с подтверждением
def delete_product():
    print("\nУДАЛЕНИЕ ПРОДУКТА")

    name = input("Какой продукт удалить? ").strip()

    if name not in products:
        print("Такого продукта нет!")
        return

    confirm = input(
        f"Ты действительно хочешь удалить {name}? (да/нет): "
    ).strip().lower()

    if confirm == "да":
        del products[name]
        print("Продукт успешно удалён!")
    else:
        print("Удаление отменено.")


# Изменяем количество продукта
def update_product():
    name = input("Какой продукт изменить? ").strip()

    if name not in products:
        print("Такого продукта нет!")
        return

    print(f"Текущее количество: {products[name]:g} кг")

    try:
        new_quantity = float(
            input("Введите новое количество в кг: ")
        )

        if new_quantity <= 0:
            print("Количество должно быть больше нуля!")
            return

        products[name] = new_quantity
        print("Количество успешно изменено!")

    except ValueError:
        print("Ошибка! Введите число.")


# Сохраняем продукты
def save_products():
    with open("products.json", "w", encoding="utf-8") as file:
        json.dump(products, file, ensure_ascii=False, indent=4)


# Главное меню
while True:
    print("\n===== УЧЁТ ПРОДУКТОВ БАРА =====")
    print("1. Посмотреть продукты")
    print("2. Добавить продукт")
    print("3. Списать продукт")
    print("4. Удалить продукт")
    print("5. Изменить количество продукта")
    print("6. Найти продукт")
    print("7. Выйти")

    choice = input("Выберите действие: ").strip()

    if choice == "1":
        show_products()

    elif choice == "2":
        add_product()
        save_products()

    elif choice == "3":
        remove_product()
        save_products()

    elif choice == "4":
        delete_product()
        save_products()

    elif choice == "5":
        update_product()
        save_products()

    elif choice == "6":
        search_product()

    elif choice == "7":
        save_products()
        print("Данные сохранены. До свидания!")
        break

    else:
        print("Такого пункта нет. Попробуйте ещё раз.")
