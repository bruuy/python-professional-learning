import pytest

from inventory.manager import Inventory
from inventory.product import Product


@pytest.fixture
def store():
    return Inventory()

@pytest.fixture
def laptop():
    return Product("Laptop", 8000000, 10)

@pytest.fixture
def store_with_laptop(store, laptop):
    # setup
    store.add_product(laptop)

    yield store # mengirim store keluar sampai fungsi selesai digunakan

    # teardown
    store.products.clear() # baris kode setelah fungsi selesai baik sukses maupun gagal

@pytest.fixture
def opened_file(tmp_path):
    file_path = tmp_path / "example.text"
    file = file_path.open("w+", encoding="utf-8")
    try:
        yield file
    finally:
        file.close()

def test_add_product(store_with_laptop):

    assert len(store_with_laptop.products) == 1
    assert store_with_laptop.products[0].name == "Laptop"

def test_add_stock(store_with_laptop):
    store_with_laptop.add_stock("Laptop", 5)
    found_product = store_with_laptop.find_product("Laptop")

    assert found_product.stock == 15

def test_reduce_stock_insufficient(store, laptop): # error
    store.add_product(laptop)

    with pytest.raises(ValueError):
        store.reduce_stock("Laptop", 15)

def test_reduce_stock(store, laptop):
    store.add_product(laptop)
    store.reduce_stock("Laptop", 3)

    assert store.products[0].stock == 7

def test_reduce_stock_product_not_found(capsys, store):
    store.reduce_stock("Keyboard", 3)

    captured = capsys.readouterr()

    assert captured.out.strip() == "Product not found"

def test_remove_product(store, laptop):
    store.add_product(laptop)
    assert len(store.products) == 1

    store.remove_product("Laptop")
    assert len(store.products) == 0

def test_remove_product_not_found(capsys, store):
    store.remove_product("Laptop")

    captured = capsys.readouterr()

    assert captured.out.strip() == "Product not found"
    assert store.products == []

def test_find_product(store, laptop):
    store.add_product(laptop)
    assert len(store.products) == 1

    found_product = store.find_product("Laptop")
    assert found_product is laptop

def test_find_product_not_found(store, laptop):
    store.add_product(laptop)

    found_product = store.find_product("Keyboard")
    assert found_product is None

# test yang berkaitan dengan produk
def test_product_negative_stock():
    with pytest.raises(ValueError):
        Product("Laptop", 8000000, -5)

def test_product_invalid_stock_type():
    with pytest.raises(TypeError):
        Product("Laptop", 8000000, "10")

def test_product_invalid_price():
    with pytest.raises(ValueError):
        Product("Laptop", 0, 10)

def test_product_invalid_price_type():
    with pytest.raises(TypeError):
        Product("Laptop", "8000000", 10)

@pytest.mark.parametrize(
        "amount, expected",
        [
            (1, 11),
            (3, 13),
            (5, 15),
        ]
)
def test_product_add_stock(laptop, amount, expected): 
    laptop.add_stock(amount)
    assert laptop.stock == expected

@pytest.mark.parametrize(
        "amount",
        [0, -1, -5]
)
def test_product_add_stock_invalid_amount(laptop, amount):
    with pytest.raises(ValueError):
        laptop.add_stock(amount)

    assert laptop.stock == 10

def test_product_reduce_stock(laptop):
    laptop.reduce_stock(3)

    assert laptop.stock == 7

def test_product_reduce_stock_invalid_amount(laptop):
    with pytest.raises(ValueError):
        laptop.reduce_stock(0)

    with pytest.raises(ValueError):
        laptop.reduce_stock(11)

    assert laptop.stock == 10

def test_product_reduce_stock_invalide_amount_type(laptop):
    with pytest.raises(TypeError):
        laptop.reduce_stock("3")

    assert laptop.stock == 10

def test_product_add_stock_invalide_amount_type(laptop):
    with pytest.raises(TypeError):
        laptop.add_stock("3")

    assert laptop.stock == 10

def test_product_add_stock_rejects_bool(laptop):
    with pytest.raises(TypeError):
        laptop.add_stock(True)
    
    assert laptop.stock == 10

def test_product_reduce_stock_rejects_bool(laptop):
    with pytest.raises(TypeError):
        laptop.reduce_stock(True)
    
    assert laptop.stock == 10

def test_product_rejects_bool_stock():
    with pytest.raises(TypeError):
        Product("Laptop", 8000000, True)

def test_product_rejects_bool_price():
    with pytest.raises(TypeError):
        Product("Laptop", True, 10)

def test_product_allows_zero_stock():
    laptop = Product("Laptop", 8000000, 0)
    assert laptop.stock == 0

def test_product_reduce_stock_to_zero(laptop):
    laptop.reduce_stock(10)

    assert laptop.stock == 0

def test_file_write_read(opened_file):
    opened_file.write("Belajar Python Backend")
    opened_file.seek(0)
    isi = opened_file.read()

    assert isi == "Belajar Python Backend"