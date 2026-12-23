class Product:
    def __init__(self, product_id, name, price, category):
        self.product_id = int(product_id)
        self.name = str(name)
        self.price = float(price)
        self.category = str(category)

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "category": self.category,
        }

    def __repr__(self):
        return f"Product({self.product_id}, {self.name!r}, {self.price}, {self.category!r})"
