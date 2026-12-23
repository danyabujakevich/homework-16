from collections import defaultdict

class DataAnalyzer:
    def calculate_total_value(self, products):
        return sum(product.price for product in products)

    def calculate_average_price(self, products):
        if not products:
            return 0
        return self.calculate_total_value(products) / len(products)

    def get_most_expensive(self, products):
        if not products:
            return None
        return max(products, key=lambda product: product.price)

    def group_by_category(self, products):
        groups = defaultdict(list)
        for product in products:
            groups[product.category].append(product)
        return dict(groups)
