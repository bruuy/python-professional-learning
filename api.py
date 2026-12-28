from fastapi import FastAPI, HTTPException

from inventory.manager import Inventory
from inventory.product import Product
from schemas import ProductCreate, ProductPatch, ProductResponse, ProductUpdate

app = FastAPI(title="Inventory Management API", version="1.0.0")

store = Inventory()

store.add_product(Product("Laptop", 8000000, 10))
store.add_product(Product("Mouse", 250000, 15))


@app.get("/products", response_model=list[ProductResponse])
def get_product() -> list[dict[str, str | float]]:
    return [
        {
            "name": product.name,
            "price": product.price,
            "stock": product.stock,
            "internal_note": "Data Internal",
        }
        for product in store.products
    ]


@app.get("/products/{product_name}", response_model=ProductResponse)
def get_product_by_name(product_name: str) -> ProductResponse:
    product = store.find_product(product_name)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return ProductResponse(
        name=product.name,
        price=product.price,
        stock=product.stock,
    )


@app.post("/products", response_model=ProductResponse, status_code=201)
def create_product(data: ProductCreate) -> ProductResponse:
    try:
        product = Product(**data.model_dump())
    except (ValueError, TypeError) as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    store.add_product(product)

    return ProductResponse(
        name=product.name,
        price=product.price,
        stock=product.stock,
    )


@app.delete("/products/{product_name}", status_code=204)
def delete_product(product_name: str) -> None:
    product = store.find_product(product_name)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    store.remove_product(product_name)


@app.patch("/products/{product_name}", response_model=ProductResponse)
def patch_product(product_name: str, data: ProductPatch) -> ProductResponse:
    product = store.find_product(product_name)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    updates = data.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(status_code=400, detail="No field provided for update")

    if any(value is None for value in updates.values()):
        raise HTTPException(status_code=422, detail="Fields cannot be null")

    if "name" in updates:
        product.name = updates["name"]

    if "price" in updates:
        product.price = updates["price"]

    if "stock" in updates:
        product.stock = updates["stock"]

    return ProductResponse(
        name=product.name,
        price=product.price,
        stock=product.stock,
    )


@app.put("/products/{product_name}", response_model=ProductResponse)
def replace_product(product_name: str, data: ProductUpdate) -> ProductResponse:
    replacement = Product(**data.model_dump())

    if not store.replace_product(product_name, replacement):
        raise HTTPException(status_code=404, detail="Product not found")

    return ProductResponse(
        name=replacement.name,
        price=replacement.price,
        stock=replacement.stock,
    )
