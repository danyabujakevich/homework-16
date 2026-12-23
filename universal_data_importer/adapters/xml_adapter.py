import xml.etree.ElementTree as ET
from .base import DataAdapter

class XMLAdapter(DataAdapter):
    def read_raw(self):
        tree = ET.parse(self.file_path)
        root = tree.getroot()
        return [
            {child.tag: child.text for child in product}
            for product in root.findall("product")
        ]
