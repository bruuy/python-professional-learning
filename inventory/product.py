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

    def add_stock(self, amount) -> None:
        valid_amount = isinstance(amount, (int, float)) and not isinstance(amount, bool)
        # validasi nilai datanya
        if valid_amount:
            if amount <= 0:
                raise ValueError("Value must be greater than 0")
        
            self._stock += amount
        else:
            raise TypeError("Amount must be an integer or float")

    def reduce_stock(self, amount) -> None:
        valid_amount = isinstance(amount, (int, float)) and not isinstance(amount, bool)
        # validasi nilainya
        if valid_amount:
            if amount <= 0:
                raise ValueError("Amount must be greater than 0")
            
            if amount > self.stock:
                raise ValueError("Insufficient stock")

            self._stock -= amount
        else:
            raise TypeError("Amount must be an integer or float")

    def display_info(self):
        print(f"Name : {self.name}")
        print(f"Price : {self.price}")
        print(f"Stock : {self.stock}")

if __name__ == "__main__":
    x = Product(123 , 2, 0)
    x.display_info()