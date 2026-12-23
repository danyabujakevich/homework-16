import pytest
from models import Product
from services.analyzer import DataAnalyzer
from services.importer import DataImporter
from adapters.json_adapter import JSONAdapter

@pytest.fixture
def products():
    return [
        Product(1, "Laptop", 1000, "Electronics"),
        Product(2, "Phone", 500, "Electronics"),
        Product(3, "Chair", 100, "Furniture"),
    ]

def test_importer_creates_products(tmp_path):
    path = tmp_path / "products.json"
    path.write_text('[{"product_id": 1, "name": "Book", "price": 10, "category": "Books"}]', encoding="utf-8")
    result = DataImporter().import_data(JSONAdapter(path))
    assert isinstance(result[0], Product)

def test_total_value(products):
    assert DataAnalyzer().calculate_total_value(products) == 1600

def test_average_price(products):
    assert DataAnalyzer().calculate_average_price(products) == pytest.approx(1600 / 3)

def test_most_expensive(products):
    assert DataAnalyzer().get_most_expensive(products).name == "Laptop"

def test_group_by_category(products):
    groups = DataAnalyzer().group_by_category(products)
    assert len(groups["Electronics"]) == 2
    assert len(groups["Furniture"]) == 1

def test_empty_average():
    assert DataAnalyzer().calculate_average_price([]) == 0

def test_empty_most_expensive():
    assert DataAnalyzer().get_most_expensive([]) is None
