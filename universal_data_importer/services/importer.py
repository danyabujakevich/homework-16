from models import Product
import logging

logger = logging.getLogger(__name__)

class DataImporter:
    def import_data(self, adapter):
        rows = adapter.read_data()
        products = [Product(**row) for row in rows]
        logger.info("Импортировано товаров: %d", len(products))
        return products
