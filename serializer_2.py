import json
from pathlib import Path


class Serializer:
    def __init__(self, json_path: str = "catalog.json"):
        """Инициализация сериализатора.

        Args:
            json_path: Путь к JSON-файлу каталога.
        """

        self.json_path = Path(json_path)

    def save_to_json(self, cards: dict) -> None:
        """Сохраняет карточки в JSON-файл.

        Args:
            cards: Словарь карточек в формате {номер: данные}.
        """

        serializable = {str(k): v for k, v in cards.items()}
        with open(self.json_path, 'w', encoding='utf-8') as f:
            json.dump(serializable, f, ensure_ascii=False, indent=2)