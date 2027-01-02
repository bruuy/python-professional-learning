import os
from collections.abc import Generator

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text
from sqlalchemy.orm import Session, sessionmaker

load_dotenv()

db_password = os.getenv("DB_PASSWORD")

if not db_password:
    raise RuntimeError("Password belum dikonfigurasi")

db_port_value = os.getenv("DB_PORT", "5432")
try:
    db_port = int(db_port_value)
except ValueError as exc:
    raise RuntimeError("DB_PORT harus berupa angka") from exc

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER", "postgres"),
    password=db_password,
    host=os.getenv("DB_HOST", "localhost"),
    port=db_port,
    database=os.getenv("DB_NAME", "inventory_db"),
)

engine = create_engine(database_url, echo=True)
SessionLocal = sessionmaker(bind=engine)


def get_db() -> Generator[Session, None, None]:
    with SessionLocal() as session:
        yield session


def check_connection() -> None:
    with engine.connect() as koneksi:
        result = koneksi.execute(text("SELECT version()"))

        print(result.scalar_one())


if __name__ == "__main__":
    check_connection()
