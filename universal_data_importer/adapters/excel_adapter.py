from openpyxl import load_workbook
from .base import DataAdapter

class ExcelAdapter(DataAdapter):
    def read_raw(self):
        workbook = load_workbook(self.file_path, read_only=True, data_only=True)
        sheet = workbook.active
        rows = sheet.iter_rows(values_only=True)
        headers = next(rows, None)
        if not headers:
            return []
        return [dict(zip(headers, row)) for row in rows]
