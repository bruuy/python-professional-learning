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

    yield store  # mengirim store keluar sampai fungsi selesai digunakan

    # teardown
    store.products.clear()  # baris kode setelah fungsi selesai baik sukses maupun gagal


@pytest.fixture
def opened_file(tmp_path):
    file_path = tmp_path / "example.text"
    file = file_path.open("w+", encoding="utf-8")
    try:
        yield file
    finally:
        file.close()
