import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_fetching_products_returns_items_and_total_is_greater_than_zero():
    r = requests.get(f"{BASE_URL}/products", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data.get("total") > 0


def test_first_product_has_a_name_and_a_price():
    r = requests.get(f"{BASE_URL}/products", timeout=10)
    assert r.status_code == 200
    response = r.json()
    products = response["data"]
    assert len(products) > 0
    first_product = response["data"][0]
    assert first_product["name"], "The first product has no name"
    assert first_product["price"] > 0, "The first product has no price"
    
    
