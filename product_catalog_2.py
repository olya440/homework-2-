import json
from deserializer_2 import (
    Deserializer,
)
from serializer_2 import (
    Serializer,
)
from product_card_2 import (
    ProductCard,
)


class ProductCatalog:
    """Менеджер каталога товаров с сериализацией в JSON."""

    def __init__(self, json_path: str = "catalog.json", txt_path: str = "data.txt") -> None:
        """Инициализирует менеджер каталога.

        Args:
            json_path: Путь к файлу JSON для хранения данных.
            txt_path: Путь к исходному файлу TXT для первого запуска.
        """

        self.serializer = Serializer(json_path)
        self.deserializer = Deserializer(json_path)
        self.product_card = ProductCard()
        self._load_catalog(txt_path)

    def _load_catalog(self, txt_path: str) -> None:
        """Загружает данные: сначала из JSON, если нет — из TXT."""

        if self.serializer.json_path.exists():
            with open(self.serializer.json_path, "r", encoding="utf-8") as f:
                raw_data = json.load(f)
            self.product_card._cards = {int(k): v for k, v in raw_data.items()}
            if self.product_card._cards:
                self.product_card._next_number = max(self.product_card._cards.keys()) + 1
            else:
                self.product_card._next_number = 1
        else:
            cards = self.deserializer.load_from_txt(txt_path)
            self.product_card._cards = cards
            if cards:
                self.product_card._next_number = max(cards.keys()) + 1
            else:
                self.product_card._next_number = 1
            self._save()

    def _save(self) -> None:
        """Сохраняет текущее состояние в JSON."""

        self.serializer.save_to_json(self.product_card._cards)

    def create_card(self, **kwargs) -> int:
        """Создаёт новую карточку и сохраняет изменения в JSON.

        Args:
            **kwargs: Параметры для создания карточки (name, quantity, status и др.).

        Returns:
            Номер созданной карточки.
        """

        card_number = self.product_card.create_card(**kwargs)
        self._save()
        return card_number

    def update_card(self, card_number: int, **kwargs) -> None:
        """Обновляет данные карточки и сохраняет изменения в JSON.

        Args:
            card_number: Номер карточки.
            **kwargs: Поля для обновления (name, quantity и др.).
        """

        self.product_card.update_card(card_number, **kwargs)
        self._save()

    def delete_card(self, card_number: int) -> None:
        """Удаляет карточку и сохраняет изменения в JSON.

        Args:
            card_number: Номер карточки для удаления.
        """

        self.product_card.delete_card(card_number)
        self._save()

    def write_off_card(self, card_number: int) -> bool:
        """Списывает карточку с учёта (только если статус 'учтено').

        Args:
            card_number: Номер карточки.

        Returns:
            True при успешном списании.
        """
        return self.product_card.write_off_card(card_number)

    def display_card(self, card: dict) -> None:
        """Отображает данные карточки в удобочитаемом формате.

        Args:
            card: Словарь с данными карточки.
        """
        self.product_card.display_card(card)

    def get_card(self, card_number: int):
        """Получает карточку по номеру.

        Args:
            card_number: Номер карточки.

        Returns:
            Словарь с данными карточки.
        """

        return self.product_card.get_card(card_number)