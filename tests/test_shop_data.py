import pytest

@pytest.mark.xfail(strict=True, reason="Known defect: orders 1, 24, 48 point to customers 9003, 9002, 9001 that don't exist")
def test_every_order_has_a_customer(db):
    rows = db.execute("""
        SELECT * FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL
    """).fetchall()
    assert len(rows) == 0, f"{len(rows)} orders have no customer: {rows}"

@pytest.mark.xfail(strict=True, reason="Known defect: faraji.bello@example.com and neema.achola@example.com are each used by 2 customers")    
def test_no_two_customers_share_an_email(db):
    rows = db.execute("""
        SELECT email, COUNT(*) FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1
    """).fetchall()
    assert len(rows) == 0, f"{len(rows)} emails are shared: {rows}"