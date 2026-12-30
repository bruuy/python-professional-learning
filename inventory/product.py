class Product:
    def __init__(self, name: str, price: int, stock: int) -> None:
        # validasi tipe datanya
        if not isinstance(name, str):
            raise TypeError("Name must be a string")

        self.name = name
        self.price = price
        self.stock = stock

    @property
    def price(self) -> int:
        return self._price

    @price.setter
    def price(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Price must be an integer")

        if value <= 0:
            raise ValueError("Price must be positive")

        self._price = value

    @property
    def stock(self) -> int:
        return self._stock

    @stock.setter
    def stock(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Stock must be an integer")

        if value < 0:
            raise ValueError("Stock cannot be negative")

        self._stock = value

    def add_stock(self, amount: int) -> None:
        valid_amount = isinstance(amount, int) and not isinstance(amount, bool)
        # validasi nilai datanya
        if valid_amount:
            if amount <= 0:
                raise ValueError("Value must be greater than 0")

            self._stock += amount
        else:
            raise TypeError("Amount must be an integer")

    def reduce_stock(self, amount: int) -> None:
        valid_amount = isinstance(amount, int) and not isinstance(amount, bool)
        # validasi nilainya
        if valid_amount:
            if amount <= 0:
                raise ValueError("Amount must be greater than 0")

            if amount > self.stock:
                raise ValueError("Insufficient stock")

            self._stock -= amount
        else:
            raise TypeError("Amount must be an integer")

    def display_info(self) -> None:
        print(f"Name : {self.name}")
        print(f"Price : {self.price}")
        print(f"Stock : {self.stock}")
