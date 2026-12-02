
-- Every order belongs to a customer that exists
SELECT * FROM orders o LEFT JOIN customers c ON c.id = o.customer_id WHERE c.id IS NULL;

-- No two customers share an email address
SELECT email, COUNT(*) AS customers_with_email FROM customers GROUP BY email HAVING COUNT(*) > 1;

-- Every order item has a quantity of at least 1
SELECT * FROM order_items WHERE QUANTITY < 1;

-- No product has negative stock
SELECT * FROM products WHERE stock < 0;

-- Every order has at least one item
SELECT * FROM orders o LEFT JOIN order_items oi ON oi.order_id = o.id WHERE oi.id IS NULL;