class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product): # menerima obj produk yang sudah dibuat
        self.products.append(product) # tambahkan ke list pada attr products

    def view_products(self):
        if not self.products:
            print("Inventory is empty")
            return 
        
        for product in self.products:
            product.display_info() 

    def find_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
            
        return None