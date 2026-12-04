import sqlite3
import pytest

@pytest.mark.parametrize("test_description,query",[
    pytest.param("Every order belongs to a customer who exists"
     ,
     """
     SELECT * FROM orders o
     LEFT JOIN customers c
     ON c.id = o.customer_id
     WHERE c.id IS NULL;
     """,marks=pytest.mark.xfail(strict=True, reason="Known defect: orders 1, 24, 48 point to customers 9003, 9002, 9001 that don't exist")),
    
    pytest.param("Every order item has a quantity above 0",
     """
     SELECT * FROM order_items
     WHERE quantity <= 0;
     """,
     marks=pytest.mark.xfail(strict=True, reason="Known defect: order items 77, 135 have qty 0 and 110, 130 have qty -2, -1")),
    
    pytest.param("Every order has at least one item",
     """
     SELECT * FROM orders o
     LEFT JOIN order_items oi
     ON oi.order_id = o.id
     WHERE oi.id IS NULL;
     """,
     marks=pytest.mark.xfail(strict=True, reason="Known defect: orders 11 and 36 have no items")),
    
    pytest.param("Every customer email is unique",
     """
     SELECT email, COUNT(*) FROM customers
     GROUP BY email
     HAVING COUNT(*) > 1;
     """,
     marks=pytest.mark.xfail(strict=True, reason="Known defect: faraji.bello and neema.achola emails are each used by 2 customers")),
    
 ("Every order item points to a product that exists",
     """
     SELECT * FROM order_items oi
     LEFT JOIN products p
     ON p.id = oi.product_id
     WHERE p.id IS NULL;
     """),

    ("Every product has a price above 0",
     """
     SELECT * FROM products
     WHERE price <= 0;
     """)
])

def test_data_rule_has_no_bad_rows(db,test_description, query):
    rows = db.execute(query).fetchall()
    print(rows)
    assert len(rows) == 0, f"{test_description}: {len(rows)} bad rows: {rows}"
    
@pytest.mark.xfail(strict=True, reason="Known defect: order 57 total is 477.90 but its items add up to 467.90")
def test_order_total_matches_its_items(db):
    rows = db.execute("""
        SELECT o.id, o.total, SUM(oi.quantity * oi.unit_price)
        FROM orders o
        JOIN order_items oi ON oi.order_id = o.id
        GROUP BY o.id;
    """).fetchall()

    wrong_totals = []
    for order_id, total, items_sum in rows:
        if round(total, 2) != round(items_sum, 2):
            wrong_totals.append((order_id, total, items_sum))

    assert len(wrong_totals) == 0, f"Orders with wrong totals: {wrong_totals}"