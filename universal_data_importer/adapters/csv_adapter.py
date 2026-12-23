import csv
from .base import DataAdapter

class CSVAdapter(DataAdapter):
    def read_raw(self):
        with self.file_path.open("r", encoding="utf-8-sig", newline="") as file:
            return list(csv.DictReader(file))
