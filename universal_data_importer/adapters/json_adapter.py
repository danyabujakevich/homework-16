import json
from .base import DataAdapter

class JSONAdapter(DataAdapter):
    def read_raw(self):
        with self.file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def normalize(self, raw):
        if isinstance(raw, dict):
            return raw.get("products", [])
        return super().normalize(raw)
