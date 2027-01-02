from collections.abc import Generator
from pathlib import Path
from typing import TextIO

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from api import app
from database import database_url, get_db
from inventory.manager import Inventory
from inventory.product import Product
from model import Base, ProductModel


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


@pytest.fixture
def test_engine() -> Generator[Engine, None, None]:
    test_url = database_url.set(database="inventory_test_db")

    if test_url.database != "inventory_test_db":
        raise RuntimeError("Test database configuration is invalid")

    engine = create_engine(test_url, echo=False)

    try:
        Base.metadata.drop_all(bind=engine)
        Base.metadata.create_all(bind=engine)

        yield engine

    finally:
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


@pytest.fixture
def db_session(test_engine: Engine) -> Generator[Session, None, None]:
    connection = test_engine.connect()
    transaction = connection.begin()

    session = Session(bind=connection, join_transaction_mode="create_savepoint")

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def client(db_session: Session) -> Generator[TestClient, None, None]:
    db_session.add_all(
        [
            ProductModel(
                name="Laptop",
                price=8000000,
                stock=10,
            ),
            ProductModel(
                name="Mouse",
                price=250000,
                stock=15,
            ),
        ]
    )

    db_session.flush()

    def override_get_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)
