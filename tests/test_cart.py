import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def get_first_product_id():
    r = requests.get(f"{BASE_URL}/products", timeout=10)
    assert r.status_code == 200
    return r.json()["data"][0]["id"]

def test_adding_a_product_to_the_cart_works(cart):
    print("cart id:", cart)
    product_id = get_first_product_id()

    r = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 10},
        timeout=10,
    )
    assert r.status_code == 200
    assert r.json() == {"result": "item added or updated"}

    r = requests.get(f"{BASE_URL}/carts/{cart}", timeout=10)
    assert r.status_code == 200
    items = r.json()["cart_items"]
    assert len(items) == 1
    assert items[0]["product_id"] == product_id
    assert items[0]["quantity"] == 10


def test_missing_quantity_is_rejected(cart):
    print("cart id:", cart)
    product_id = get_first_product_id()

    r = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id},
        headers={"Accept": "application/json"},
        timeout=10,
    )
    assert r.status_code == 422
    assert "quantity" in r.json()["message"]
