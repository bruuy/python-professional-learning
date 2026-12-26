import sys

import pytest

from inventory.product import Product


@pytest.mark.product
def test_laptop_fixture_available(laptop: Product) -> None:
    assert laptop.name == "Laptop"
    assert laptop.stock == 10


# pytest skip, Selalu melewati pengujian
@pytest.mark.skip(reason="latihan skip marker")
def test_skip_demo() -> None:
    assert False


# pytest skipif, melewati pengujian berdasarkan kondisi
@pytest.mark.skipif(
    sys.version_info < (3, 10),  # cek versi python apakah lebih lama dari 3.10
    reason="Requires Python 3.10 or newer",
)  # jika kondisi false, jalankan test untuk pastikan versinya lebih dari 3.10
def test_python_version_requirement() -> None:
    assert sys.version_info >= (3, 10)
