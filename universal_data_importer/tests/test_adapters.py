import json
import pytest
from adapters.csv_adapter import CSVAdapter
from adapters.json_adapter import JSONAdapter
from adapters.xml_adapter import XMLAdapter

@pytest.mark.parametrize("adapter_cls,filename,content", [
    (CSVAdapter, "items.csv", "product_id,name,price,category\n1,Book,10,Books\n"),
    (JSONAdapter, "items.json", '[{"product_id": 1, "name": "Book", "price": 10, "category": "Books"}]'),
    (XMLAdapter, "items.xml", "<products><product><product_id>1</product_id><name>Book</name><price>10</price><category>Books</category></product></products>"),
])
def test_adapters_return_same_structure(tmp_path, adapter_cls, filename, content):
    path = tmp_path / filename
    path.write_text(content, encoding="utf-8")
    assert adapter_cls(path).read_data() == [
        {"product_id": 1, "name": "Book", "price": 10.0, "category": "Books"}
    ]

def test_missing_required_field(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('[{"product_id": 1, "name": "Book", "price": 10}]', encoding="utf-8")
    with pytest.raises(ValueError):
        JSONAdapter(path).read_data()

def test_invalid_price(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('[{"product_id": 1, "name": "Book", "price": "abc", "category": "Books"}]', encoding="utf-8")
    with pytest.raises(ValueError):
        JSONAdapter(path).read_data()

def test_file_not_found(tmp_path):
    with pytest.raises(ValueError):
        JSONAdapter(tmp_path / "missing.json").read_data()
