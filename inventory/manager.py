from inventory.product import Product


class Inventory:
    def __init__(self) -> None:
        self.products: list[Product] = []

    def add_product(
        self, product: Product
    ) -> None:  # menerima obj produk yang sudah dibuat
        self.products.append(product)  # tambahkan ke list pada attr products

    def view_products(self) -> None:
        if not self.products:
            print("Inventory is empty")
            return

        for product in self.products:
            product.display_info()

    def find_product(self, name: str) -> Product | None:
        for product in self.products:
            if product.name.lower() == name.lower():
                return product

        return None

    def remove_product(self, name: str) -> None:
        product = self.find_product(name)
        if product is None:
            print("Product not found")
            return

        self.products.remove(product)

    def add_stock(self, name: str, amount: float) -> None:
        product = self.find_product(name)
        if product is None:
            print("Product not found")
            return

        product.add_stock(amount)

    def reduce_stock(self, name: str, amount: float) -> None:
        product = self.find_product(name)
        if product is None:
            print("Product not found")
            return

        product.reduce_stock(amount)

    def replace_product(self, name: str, replacement: Product) -> bool:
        for index, product in enumerate(self.products):
            if product.name.lower() == name.lower():
                self.products[index] = replacement
                return True

        return False
