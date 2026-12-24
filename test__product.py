import pytest


@pytest.mark.product
def test_laptop_fixture_available(laptop):
    assert laptop.name == "Laptop"
    assert laptop.stock == 10