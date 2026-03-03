class ProductCard:
    """Класс для управления карточками товаров."""

    STATUSES = {
        "ожидание": "Ожидание приема",
        "учтено": "Состоит/принято к учету",
        "списано": "Списано",
    }

    _STATUS_MAP = {
        "Новое": "учтено",
        "Новый остаток": "учтено",
        "Повреждено": "ожидание",
        "Новая партия": "учтено",
        "Испорчено": "списано",
        "Неликвид": "списано",
        "Остаток": "учтено",
        "Уценённое": "учтено"
    }

    def __init__(self) -> None:
        """Инициализация системы управления карточками."""

        self._cards = {}
        self._next_number = 1

    def _get_article(self, card_number: int) -> str:
        """Геттер для артикула товара.

        Args:
            card_number: Номер карточки.

        Returns:
            Артикул товара.
        """

        card = self.get_card(card_number)

        return card["article"]

    def _set_article(self, card_number: int, value: str) -> None:
        """Сеттер для артикула товара.

        Args:
            card_number: Номер карточки.
            value: Новый артикул.
        """

        if not value or not value.strip():
            raise ValueError("Артикул должен быть указан")
        self._cards[card_number]["article"] = value.strip()

    def _get_name(self, card_number: int) -> str:
        """Геттер для наименования.

        Args:
            card_number: Номер карточки.

        Returns:
            Наименование товара.
        """

        card = self.get_card(card_number)

        return card["name"]

    def _set_name(self, card_number: int, value: str) -> None:
        """Сеттер для наименования.

        Args:
            card_number: Номер карточки.
            value: Новое наименование.
        """

        if not value or len(value.strip()) < 2:
            raise ValueError("Наименование должно содержать не менее двух символов")
        self._cards[card_number]["name"] = value

    def _get_quantity(self, card_number: int) -> int:
        """Геттер для количества товара.

        Args:
            card_number: Номер карточки.

        Returns:
            Количество товара.
        """

        card = self.get_card(card_number)

        return card["quantity"]

    def _set_quantity(self, card_number: int, value: int) -> None:
        """Сеттер для количества.

        Args:
            card_number: Номер карточки.
            value: Новое количество.
        """

        if value < 0:
            raise ValueError("Количество не может быть отрицательным")
        self._cards[card_number]["quantity"] = value

    def _get_status(self, card_number: int) -> str:
        """Геттер для статуса.

        Args:
            card_number: Номер карточки.

        Returns:
            Статус карточки.
        """

        card = self.get_card(card_number)

        return card["status"]

    def _set_status(self, card_number: int, value: str) -> None:
        """Сеттер для статуса.

        Args:
            card_number: Номер карточки.
            value: Новый статус.
        """

        status_lower = value.lower()
        if status_lower not in self.STATUSES:
            raise ValueError("Некорректное состояние")
        self._cards[card_number]["status"] = status_lower

    def _get_supplier(self, card_number: int) -> str:
        """Геттер для поставщика.

        Args:
            card_number: Номер карточки.

        Returns:
            Наименование поставщика.
        """

        card = self.get_card(card_number)

        return card["supplier"]

    def _set_supplier(self, card_number: int, value: str) -> None:
        """Сеттер для поставщика.

        Args:
            card_number: Номер карточки.
            value: Новое наименование поставщика.
        """

        if not value or len(value.strip()) < 2:
            raise ValueError("Поставщик должен быть указан")
        self._cards[card_number]["supplier"] = value

    def _get_manufacturer(self, card_number: int) -> str:
        """Геттер для производителя.

        Args:
            card_number: Номер карточки.

        Returns:
            Наименование производителя.
        """

        card = self.get_card(card_number)

        return card["manufacturer"]

    def _set_manufacturer(self, card_number: int, value: str) -> None:
        """Сеттер для производителя.

        Args:
            card_number: Номер карточки.
            value: Новое наименование производителя.
        """

        if not value or len(value.strip()) < 2:
            raise ValueError("Производитель должен быть указан")
        self._cards[card_number]["manufacturer"] = value

    def _get_cost(self, card_number: int) -> float:
        """Геттер для стоимости.

        Args:
            card_number: Номер карточки.

        Returns:
            Стоимость товара.
        """

        card = self.get_card(card_number)

        return card["cost"]

    def _set_cost(self, card_number: int, value: float) -> None:
        """Сеттер для стоимости.

        Args:
            card_number: Номер карточки.
            value: Новая стоимость.
        """

        if value < 0:
            raise ValueError("Стоимость не может быть отрицательной")
        self._cards[card_number]["cost"] = value

    def _get_location(self, card_number: int) -> str:
        """Геттер для местоположения.

        Args:
            card_number: Номер карточки.

        Returns:
            Местоположение.
        """

        card = self.get_card(card_number)

        return card["location"]

    def _set_location(self, card_number: int, value: str) -> None:
        """Сеттер для местоположения.

        Args:
            card_number: Номер карточки.
            value: Новое местоположение.
        """

        if not value or len(value.strip()) < 2:
            raise ValueError("Местоположение должно быть указано")
        self._cards[card_number]["location"] = value

    def _get_city(self, card_number: int) -> str:
        """Геттер для города.

        Args:
            card_number: Номер карточки.

        Returns:
            Город.
        """

        card = self.get_card(card_number)

        return card["city"]

    def _set_city(self, card_number: int, value: str) -> None:
        """Сеттер для города.

        Args:
            card_number: Номер карточки.
            value: Новый город.
        """

        if not value or len(value.strip()) < 2:
            raise ValueError("Город должен быть указан")
        self._cards[card_number]["city"] = value


    def create_card(
            self,
            article: str,
            name: str,
            quantity: int,
            status: str,
            supplier: str,
            manufacturer: str,
            cost: float,
            location: str,
            city: str,
    ) -> int:
        """Создает новую карточку товара.

        Args:
            article: Артикул товара (обязательный).
            name: Наименование товара (минимум 2 символа).
            quantity: Количество товара (неотрицательное).
            status: Статус товара (ожидание/учтено/списано).
            supplier: Поставщик (минимум 2 символа).
            manufacturer: Производитель (обязательный).
            cost: Стоимость товара (неотрицательная).
            location: Местоположение товара (обязательное).
            city: Город (обязательный).

        Returns:
            Номер созданной карточки.
        """

        temp_number = self._next_number
        self._cards[temp_number] = {
            "article": "",
            "number": temp_number,
            "name": "",
            "quantity": 0,
            "status": "учтено",
            "supplier": "",
            "manufacturer": manufacturer,
            "cost": 0.0,
            "location": location,
            "city": city,
        }

        try:
            self._set_article(temp_number, article)
            self._set_name(temp_number, name)
            self._set_quantity(temp_number, quantity)
            self._set_status(temp_number, status)
            self._set_supplier(temp_number, supplier)
            self._set_manufacturer(temp_number, manufacturer)
            self._set_cost(temp_number, cost)
            self._set_location(temp_number, location)
            self._set_city(temp_number, city)

        except ValueError as e:
            del self._cards[temp_number]

            raise ValueError(f"Ошибка валидации данных: {e}")

        card_number = self._next_number
        self._next_number += 1

        return card_number

    def get_card(self, card_number: int) -> dict:
        """Получает карточку по номеру.

        Args:
            card_number: Номер карточки.

        Returns:
            Словарь с данными карточки.
        """

        if card_number not in self._cards:
            raise ValueError(f"\nКарточка с номером {card_number} не найдена")

        return self._cards[card_number]

    def write_off_card(self, card_number: int) -> bool:
        """Списывает карточку с учёта (только если статус 'учтено').

        Args:
            card_number: Номер карточки.

        Returns:
            True при успешном списании.
        """

        card = self.get_card(card_number)
        if card["status"] != "учтено":
            raise ValueError("\nСписание возможно только для карточек в состоянии: Состоит/принято к учету")

        card["status"] = "списано"
        card["quantity"] = 0
        return True

    def update_card(self, card_number: int, **kwargs) -> None:
        """Изменяет данные карточки с валидацией через сеттеры.

        Args:
            card_number: Номер карточки.
            **kwargs: Пары поле = значение для обновления.
        """

        card = self.get_card(card_number)
        old_card = card.copy()

        try:
            field_setters = {
                "article": self._set_article,
                "name": self._set_name,
                "quantity": self._set_quantity,
                "status": self._set_status,
                "supplier": self._set_supplier,
                "manufacturer": self._set_manufacturer,
                "cost": self._set_cost,
                "location": self._set_location,
                "city": self._set_city,
            }

            for field, value in kwargs.items():
                if field in field_setters:
                    field_setters[field](card_number, value)
                elif field in card and field not in ["number"]:
                    card[field] = value

        except Exception as e:
            self._cards[card_number] = old_card

            raise ValueError(f"Ошибка изменения: {e}")

    def display_card(self, card: dict) -> None:
        """Выводит данные карточки в удобочитаемом формате.

        Args:
            card: Словарь с данными карточки.
        """

        status = self.STATUSES.get(card["status"], card["status"])
        print(f"\nНомер: {card['number']} | Артикул: {card['article']}")
        print(f"Наименование: {card['name']}")
        print(f"Количество: {card['quantity']}")
        print(f"Состояние: {status}")
        print(f"Стоимость: {card['cost']:.2f} руб.")
        print(f"Поставщик: {card['supplier']}")
        print(f"Производитель: {card['manufacturer']}")
        print(f"Местоположение: {card['location']}")
        print(f"Город: {card['city']}")

    def delete_card(self, card_number: int) -> None:
        """Удалит карточку.

        Args:
            card_number: Номер карточки.
        """

        if card_number not in self._cards:
            raise ValueError(f"\nКарточка с номером {card_number} не найдена")
        del self._cards[card_number]