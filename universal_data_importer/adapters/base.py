from abc import ABC, abstractmethod
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class DataAdapter(ABC):
    REQUIRED_FIELDS = {"product_id", "name", "price", "category"}

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    @abstractmethod
    def read_raw(self):
        """Read file and return format-specific data."""

    def read_data(self):
        """Convert input into one common list-of-dictionaries structure."""
        try:
            raw = self.read_raw()
            rows = self.normalize(raw)
            result = []
            for number, row in enumerate(rows, start=1):
                if not isinstance(row, dict):
                    raise ValueError(f"Строка {number}: ожидался объект с полями товара")
                missing = self.REQUIRED_FIELDS - set(row.keys())
                if missing:
                    raise ValueError(f"Строка {number}: отсутствуют поля: {', '.join(sorted(missing))}")
                try:
                    price = float(row["price"])
                    product_id = int(row["product_id"])
                except (TypeError, ValueError):
                    raise ValueError(f"Строка {number}: ID должен быть целым числом, цена — числом")
                if price < 0:
                    raise ValueError(f"Строка {number}: цена не может быть отрицательной")
                result.append({
                    "product_id": product_id,
                    "name": str(row["name"]),
                    "price": price,
                    "category": str(row["category"]),
                })
            logger.info("Прочитан файл %s: %d товаров", self.file_path, len(result))
            return result
        except (OSError, UnicodeError) as error:
            logger.exception("Не удалось прочитать файл %s", self.file_path)
            raise ValueError(f"Ошибка чтения файла {self.file_path}: {error}") from error

    def normalize(self, raw):
        if not isinstance(raw, list):
            raise ValueError("Файл должен содержать список товаров")
        return raw
