from pathlib import Path
from adapters import CSVAdapter, JSONAdapter, XMLAdapter, YAMLAdapter, ExcelAdapter

ADAPTERS = {
    ".csv": CSVAdapter,
    ".json": JSONAdapter,
    ".xml": XMLAdapter,
    ".yaml": YAMLAdapter,
    ".yml": YAMLAdapter,
    ".xlsx": ExcelAdapter,
}

def create_adapter(file_path):
    extension = Path(file_path).suffix.lower()
    adapter_class = ADAPTERS.get(extension)
    if adapter_class is None:
        raise ValueError(f"Неподдерживаемый формат: {extension}")
    return adapter_class(file_path)
