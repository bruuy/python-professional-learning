class Product:
    def __init__(self, name, price, stock):
        # validasi tipe datanya
        valid_name = isinstance(name, str)
        valid_price = isinstance(price, (int, float)) and not isinstance(price, bool)
        valid_stock = isinstance(stock, (int, float)) and not isinstance(stock, bool)
        if (valid_price and valid_stock) and valid_name:
            # validasi nilai price dan stock
            if price <= 0 or stock < 0:
                raise ValueError("Invalid product values")
            # jika datanya integer dan valid
            self.name = name 
            self.price = price 
            self._stock = stock
        else:
            # jika datanya bukan integer    
            raise TypeError("Value must be valid type")

    @property
    def stock(self):
        return self._stock

    def display_info(self):
        print(f"Name : {self.name}")
        print(f"Price : {self.price}")
        print(f"Stock : {self.stock}")

if __name__ == "__main__":
    x = Product(123 , 2, 0)
    x.display_info()