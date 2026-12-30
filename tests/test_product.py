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


def test_product_set_stock(laptop: Product) -> None:
    laptop.stock = 25

    assert laptop.stock == 25


def test_product_set_stock_negative(laptop: Product) -> None:
    with pytest.raises(ValueError):
        laptop.stock = -5

    assert laptop.stock == 10


def test_product_set_stock_reject_bool(laptop: Product) -> None:
    with pytest.raises(TypeError):
        laptop.stock = True

    assert laptop.stock == 10


def test_product_set_price(laptop: Product) -> None:
    laptop.price = 9000000

    assert laptop.price == 9000000


def test_product_set_price_reject_bool(laptop: Product) -> None:
    with pytest.raises(TypeError):
        laptop.price = True

    assert laptop.price == 8000000


def test_product_set_price_negative(laptop: Product) -> None:
    with pytest.raises(ValueError):
        laptop.price = -5

    assert laptop.price == 8000000


def test_product_set_price_float(laptop: Product) -> None:
    with pytest.raises(TypeError):
        setattr(laptop, "price", 9.500)

    assert laptop.price == 8000000
