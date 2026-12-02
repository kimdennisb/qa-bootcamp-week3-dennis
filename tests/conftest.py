import pytest, requests, sqlite3
from pathlib import Path

BASE_URL = "https://api.practicesoftwaretesting.com"
DB_PATH = Path(__file__).parent.parent / "data" / "shop.db"


@pytest.fixture
def cart():
    r = requests.post(f"{BASE_URL}/carts",timeout=10)
    assert r.status_code == 201
    response = r.json()
    cart_id = response.get("id")
    
    yield cart_id
    requests.delete(f"{BASE_URL}/carts/{cart_id}",timeout=10)
    
@pytest.fixture
def db():
    conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    yield conn
    conn.close()