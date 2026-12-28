from fastapi.testclient import TestClient


def test_create_product(client: TestClient) -> None:
    response = client.post(
        "/products",
        json={
            "name": "Keyboard",
            "price": 350000,
            "stock": 20,
        },
    )

    assert response.status_code == 201
    assert response.json() == {
        "name": "Keyboard",
        "price": 350000,
        "stock": 20,
    }

    product_response = client.get("/products")

    assert product_response.status_code == 200
    assert len(product_response.json()) == 3


def test_get_products(client: TestClient) -> None:
    response = client.get("/products")

    assert response.status_code == 200
    assert response.json() == [
        {
            "name": "Laptop",
            "price": 8000000,
            "stock": 10,
        },
        {
            "name": "Mouse",
            "price": 250000,
            "stock": 15,
        },
    ]


def test_create_product_missing_stock(client: TestClient) -> None:
    response = client.post(
        "/products",
        json={
            "name": "Keyboard",
            "price": 350000,
        },
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "stock"]


def test_get_product_not_found(client: TestClient) -> None:
    response = client.get("/products/keyboard")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_patch_product_price(client: TestClient) -> None:
    response = client.patch("/products/mouse", json={"price": 300000})

    assert response.status_code == 200
    assert response.json() == {
        "name": "Mouse",
        "price": 300000,
        "stock": 15,
    }


def test_patch_product_stock(client: TestClient) -> None:
    response = client.patch("/products/mouse", json={"stock": 25})

    assert response.status_code == 200
    assert response.json() == {
        "name": "Mouse",
        "price": 250000,
        "stock": 25,
    }


def test_patch_product_multiple_fields(client: TestClient) -> None:
    response = client.patch("/products/mouse", json={"price": 350000, "stock": 30})

    assert response.status_code == 200
    assert response.json() == {
        "name": "Mouse",
        "price": 350000,
        "stock": 30,
    }


def test_patch_product_negative_stock(client: TestClient) -> None:
    response = client.patch("/products/mouse", json={"stock": -5})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "stock"]


def test_delete_product(client: TestClient) -> None:
    response = client.delete("/products/mouse")

    assert response.status_code == 204

    product_response = client.get("/products")

    assert product_response.status_code == 200
    assert product_response.json() == [
        {
            "name": "Laptop",
            "price": 8000000,
            "stock": 10,
        }
    ]


def test_delete_product_not_found(client: TestClient) -> None:
    response = client.delete("/products/keyboard")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_put_product(client: TestClient) -> None:
    response = client.put(
        "/products/mouse", json={"name": "Wireless Mouse", "price": 350000, "stock": 5}
    )

    assert response.status_code == 200
    assert response.json() == {"name": "Wireless Mouse", "price": 350000, "stock": 5}

    product_response = client.get("/products")

    assert [product["name"] for product in product_response.json()] == [
        "Laptop",
        "Wireless Mouse",
    ]


def test_put_product_not_found(client: TestClient) -> None:
    response = client.put(
        "/products/keyboard",
        json={"name": "Wireless Mouse", "price": 350000, "stock": 5},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"
