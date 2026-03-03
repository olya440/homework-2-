from product_catalog_2 import (
    ProductCatalog,
)


def console() -> None:
    """Запускает консольный интерфейс для управления каталогом товаров."""

    catalog = ProductCatalog()

    while True:
        print("\nСистема управления карточками товаров")
        print("1. Создать новую карточку")
        print("2. Просмотреть карточку")
        print("3. Изменить данные")
        print("4. Списать карточку")
        print("5. Удалить карточку")
        print("0. Выход")

        try:
            choice = int(input("Выберите действие: ").strip())
        except ValueError:
            print("Ошибка: введите число от 0 до 6")

            continue

        if choice == 0:
            break

        elif choice == 5:
            try:
                card_number = int(input("Номер карточки для удаления:"))
                catalog.delete_card(card_number)

                print("Карточка удалена.")
            except ValueError as e:
                print(f"Ошибка {e}")

        elif choice == 1:
            try:
                name = input("Наименование товара: ").strip()
                article = input("Артикул: ").strip()
                quantity = int(input("Количество: "))
                status = input("Состояние: ").strip()
                supplier = input("Поставщик: ").strip()
                manufacturer = input("Производитель: ").strip()
                cost = float(input("Стоимость: "))
                location = input("Местоположение: ").strip()
                city = input("Город: ").strip()
                card_number = catalog.create_card(
                    name=name,
                    article=article,
                    quantity=quantity,
                    status=status,
                    supplier=supplier,
                    manufacturer=manufacturer,
                    cost=cost,
                    location=location,
                    city=city
                )

                print(f"\nКарточка создана. Номер: {card_number}")
                catalog.display_card(catalog.get_card(card_number))

            except ValueError as e:
                print(f"\nОшибка: {e}")
            except Exception as e:
                print(f"\nНеожиданная ошибка: {e}")

        elif choice == 2:
            try:
                card_number = int(input("Введите номер карточки: ").strip())
                card = catalog.get_card(card_number)

                print("\nДанные карты:")
                catalog.display_card(card)
            except ValueError as e:
                print(f"\nОшибка: {e}")

        elif choice == 3:
            try:
                card_number = int(
                    input("Введите номер карточки для изменения: ").strip()
                )

                print("\nКакое поле изменить?")
                print("1. Наименование")
                print("2. Количество")
                print("3. Состояние")
                print("4. Стоимость")
                print("5. Местоположение")
                print("6. Примечания")

                field_choice = input("Выберите поле (1-6): ").strip()
                field_map = {
                    "1": "name",
                    "2": "quantity",
                    "3": "status",
                    "4": "cost",
                    "5": "location",
                    "6": "notes",
                }

                if field_choice not in field_map:
                    print("Некорректный выбор")
                else:
                    field = field_map[field_choice]
                    new_value = input(f"Новое значение для '{field}': ").strip()

                    if field == "quantity":
                        new_value = int(new_value)
                    elif field == "cost":
                        new_value = float(new_value)

                    catalog.update_card(card_number, **{field: new_value})

                    print("\nДанные успешно обновлены!")
                    catalog.display_card(catalog.get_card(card_number))

            except ValueError as e:
                print(f"\nОшибка: {e}")
            except Exception as e:
                print(f"\nОшибка: {e}")

        elif choice == 4:
            try:
                card_number = int(
                    input("Введите номер карточки для списания: ").strip()
                )
                card = catalog.get_card(card_number)

                if card["status"] != "учтено":
                    print("Ошибка: Списание разрешено только для карточек в состоянии учтено.")
                else:
                    catalog.write_off_card(card_number)

                    print("Карточка успешно списана!")
                    catalog.display_card(catalog.get_card(card_number))

            except ValueError as e:
                print(f"Ошибка: {e}")

if __name__ == "__main__":
    console()