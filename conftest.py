from collections.abc import Generator
from pathlib import Path
from typing import TextIO

import pytest

from inventory.manager import Inventory
from inventory.product import Product


@pytest.fixture
def store() -> Inventory:
    return Inventory()


@pytest.fixture
def laptop() -> Product:
    return Product("Laptop", 8000000, 10)


@pytest.fixture
def store_with_laptop(
    store: Inventory, laptop: Product
) -> Generator[Inventory, None, None]:
    # setup
    store.add_product(laptop)

    yield store  # mengirim store keluar sampai fungsi selesai digunakan

    # teardown
    store.products.clear()  # baris kode setelah fungsi selesai baik sukses maupun gagal


@pytest.fixture
def opened_file(tmp_path: Path) -> Generator[TextIO, None, None]:
    file_path = tmp_path / "example.text"
    file = file_path.open("w+", encoding="utf-8")
    try:
        yield file
    finally:
        file.close()
