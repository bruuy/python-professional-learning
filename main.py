from greetings.messages import farewell, greet, introduce
from inventory.manager import Inventory
from inventory.product import Product


def main() -> None:
    message = greet("Bruuy")
    goodbye = farewell("Bruuy")
    introduction = introduce("Bruuy", "Python Backend Development")
    print(message)
    print(goodbye)
    print(introduction)

    # buat obj
    laptop = Product("Laptop", 8000000, 10)
    mouse = Product("Mouse", 250000, 15)

    store = Inventory()
    # add obj
    store.add_product(laptop)
    store.add_product(mouse)

    store.add_stock("Laptop", 5)
    store.reduce_stock("Laptop", 3)

    store.reduce_stock("Laptop", 100)
    store.view_products()


if __name__ == "__main__":
    main()
