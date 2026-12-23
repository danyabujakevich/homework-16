import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path

class DataExporter:
    def export_csv(self, products, file_path):
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        rows = [p.to_dict() for p in products]
        with path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["product_id", "name", "price", "category"])
            writer.writeheader()
            writer.writerows(rows)

    def export_json(self, products, file_path):
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            json.dump([p.to_dict() for p in products], file, ensure_ascii=False, indent=4)

    def export_xml(self, products, file_path):
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        root = ET.Element("products")
        for product in products:
            item = ET.SubElement(root, "product")
            for key, value in product.to_dict().items():
                ET.SubElement(item, key).text = str(value)
        ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)

    def export_report(self, report, file_path, file_format):
        """Export a simple analysis report as CSV, JSON or XML."""
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        if file_format == "json":
            path.write_text(json.dumps(report, ensure_ascii=False, indent=4), encoding="utf-8")
        elif file_format == "csv":
            with path.open("w", encoding="utf-8", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Показатель", "Значение"])
                writer.writerows(report.items())
        elif file_format == "xml":
            root = ET.Element("report")
            for key, value in report.items():
                ET.SubElement(root, key).text = str(value)
            ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
        else:
            raise ValueError("Формат отчёта должен быть csv, json или xml")
