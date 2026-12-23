import yaml
from .base import DataAdapter

class YAMLAdapter(DataAdapter):
    def read_raw(self):
        with self.file_path.open("r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    def normalize(self, raw):
        if isinstance(raw, dict):
            return raw.get("products", [])
        return super().normalize(raw)
