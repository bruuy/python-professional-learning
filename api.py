from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from inventory.manager import Inventory
from inventory.product import Product
from model import ProductModel
from schemas import ProductCreate, ProductPatch, ProductResponse, ProductUpdate

app = FastAPI(title="Inventory Management API", version="1.0.0")

store = Inventory()

store.add_product(Product("Laptop", 8000000, 10))
store.add_product(Product("Mouse", 250000, 15))


@app.get("/products", response_model=list[ProductResponse])
def get_product(session: Annotated[Session, Depends(get_db)]) -> list[ProductModel]:
    products = session.scalars(select(ProductModel).order_by(ProductModel.id)).all()
    return list(products)


@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product_by_id(
    product_id: int, session: Annotated[Session, Depends(get_db)]
) -> ProductModel:
    product = session.get(ProductModel, product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@app.post("/products", response_model=ProductResponse, status_code=201)
def create_product(
    data: ProductCreate, session: Annotated[Session, Depends(get_db)]
) -> ProductModel:
    product = ProductModel(**data.model_dump())
    session.add(product)
    session.commit()

    session.refresh(product)

    return product


@app.delete("/products/{product_id}", status_code=204)
def delete_product(
    product_id: int, session: Annotated[Session, Depends(get_db)]
) -> None:
    product = session.get(ProductModel, product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    session.delete(product)
    session.commit()


@app.patch("/products/{product_id}", response_model=ProductResponse)
def patch_product(
    product_id: int, data: ProductPatch, session: Annotated[Session, Depends(get_db)]
) -> ProductModel:
    product = session.get(ProductModel, product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    updates = data.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(status_code=400, detail="No field provided for update")

    if any(value is None for value in updates.values()):
        raise HTTPException(status_code=422, detail="Fields cannot be null")

    for (
        field,
        value,
    ) in updates.items():
        setattr(product, field, value)

    session.commit()
    session.refresh(product)

    return product


@app.put("/products/{product_id}", response_model=ProductResponse)
def replace_product(
    product_id: int, data: ProductUpdate, session: Annotated[Session, Depends(get_db)]
) -> ProductModel:
    product = session.get(ProductModel, product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    product.name = data.name
    product.price = data.price
    product.stock = data.stock

    session.commit()
    session.refresh(product)

    return product
