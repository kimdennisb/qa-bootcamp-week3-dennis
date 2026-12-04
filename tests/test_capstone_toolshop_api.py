import requests, pytest

TOOLSHOP_API = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}

def get_first_product_id():
    r = requests.get(f"{TOOLSHOP_API}/products", timeout=10)
    assert r.status_code == 200
    return r.json()["data"][0]["id"]

def test_added_item_is_saved_in_the_cart(cart):
    product_id = get_first_product_id()

    r = requests.post(
        f"{TOOLSHOP_API}/carts/{cart}",
        json={"product_id": product_id, "quantity": 2},
        headers=HEADERS,
        timeout=10,
    )
    assert r.status_code == 200

    r = requests.get(f"{TOOLSHOP_API}/carts/{cart}", headers=HEADERS, timeout=10)
    #print(r.json())
    assert r.status_code == 200
    items = r.json()["cart_items"]
    assert len(items) == 1
    assert items[0]["product_id"] == product_id
    assert items[0]["quantity"] == 2
    
@pytest.mark.parametrize("missing_field", ["product_id", "quantity"])
def test_item_with_missing_field_is_rejected(cart, missing_field):
    body = {"product_id": get_first_product_id(), "quantity": 1}
    del body[missing_field]

    r = requests.post(f"{TOOLSHOP_API}/carts/{cart}", json=body, headers=HEADERS, timeout=10)
    #print(r.json())
    assert r.status_code == 422
    # missing_field.replace("_", " ") is to remove the _ in product_id
    assert missing_field.replace("_", " ") in r.json()["message"]
    r = requests.get(f"{TOOLSHOP_API}/carts/{cart}", headers=HEADERS, timeout=10)
    print(r.json())
    assert r.json()["cart_items"] == []
    
def test_deleted_cart_is_gone(cart):
    r = requests.delete(f"{TOOLSHOP_API}/carts/{cart}", headers=HEADERS, timeout=10)
    assert r.status_code == 204

    r = requests.get(f"{TOOLSHOP_API}/carts/{cart}", headers=HEADERS, timeout=10)
    assert r.status_code == 404