import csv
from pathlib import Path


class Deserializer:
    """Создание класса для чтения данных"""

    def __init__(self, json_path: str = "catalog.json") -> None:
        """Инициализация десериализатора.

        Args:
            json_path: Путь к JSON-файлу каталога.
        """

        self.json_path = Path(json_path)

    def load_from_txt(self, filepath: str = "data.txt") -> dict:
        """Загружает данные из TXT-файла и преобразует в словарь карточек.

        Args:
            filepath: Путь к TXT-файлу с данными.

        Returns:
            Словарь карточек в формате {номер: данные}.
        """

        cards = {}
        next_number = 1

        with open(filepath, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                status_map = {
                    "Новое": "учтено",
                    "Новый остаток": "учтено",
                    "Повреждено": "ожидание",
                    "Новая партия": "учтено",
                    "Испорчено": "списано",
                    "Неликвид": "списано",
                    "Остаток": "учтено",
                    "Уценённое": "учтено"
                }
                status = status_map.get(row["Состояние", "учтено"])

                cost_str = row["Стоимость"].replace(" руб.", "").replace(" ", "")
                cost = float(cost_str)

                card = {
                    "number": next_number,
                    "article": row["ID"],
                    "name": row["Наименование"],
                    "quantity": int(row["Количество"]),
                    "status": status,
                    "supplier": row["Поставщик"],
                    "manufacturer": row["Производитель"],
                    "cost": cost,
                    "location": row["Местоположение"],
                    "city": row["Город"]
                }
                cards[next_number] = card
                next_number += 1

        return cards