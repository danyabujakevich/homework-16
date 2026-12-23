import logging
from pathlib import Path
from services.importer import DataImporter
from services.analyzer import DataAnalyzer
from services.exporter import DataExporter
from services.adapter_factory import create_adapter

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def main():
    data_dir = Path("data")
    output_dir = Path("output")
    importer = DataImporter()
    analyzer = DataAnalyzer()
    exporter = DataExporter()

    all_products = []
    for file_path in sorted(data_dir.iterdir()):
        if file_path.is_file():
            try:
                products = importer.import_data(create_adapter(file_path))
                all_products.extend(products)
            except (ValueError, OSError, Exception) as error:
                logging.error("Файл %s пропущен: %s", file_path.name, error)

    print(f"Всего товаров: {len(all_products)}")
    print(f"Общая стоимость: {analyzer.calculate_total_value(all_products):.2f}")
    print(f"Средняя цена: {analyzer.calculate_average_price(all_products):.2f}")
    print(f"Самый дорогой товар: {analyzer.get_most_expensive(all_products)}")
    print("По категориям:", {key: len(value) for key, value in analyzer.group_by_category(all_products).items()})

    exporter.export_csv(all_products, output_dir / "products.csv")
    exporter.export_json(all_products, output_dir / "products.json")
    exporter.export_xml(all_products, output_dir / "products.xml")

    expensive = analyzer.get_most_expensive(all_products)
    report = {
        "product_count": len(all_products),
        "total_value": analyzer.calculate_total_value(all_products),
        "average_price": analyzer.calculate_average_price(all_products),
        "most_expensive": expensive.name if expensive else "Нет товаров",
    }
    for fmt in ("csv", "json", "xml"):
        exporter.export_report(report, output_dir / f"report.{fmt}", fmt)

if __name__ == "__main__":
    main()
