# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `24 passed and 2 failed. The 2 failures are expected`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## My Day 12 work

| File | What it does |
|---|---|
| `sql/data-quality.sql` | Five queries that check the shop data. Each one finds the rows that break a rule: orders with a customer that doesn't exist, customers sharing an email, order items with quantity below 1, products with negative stock, and orders with no items. |
| `python_basics/` | My Python practice scripts: `syntax.py` (variables and scope), `conditionals.py` (if / elif / else), `dictionaries.py` (creating and reading dicts), `functions.py` (functions, default values, lambda) and `none.py` (how `None` is falsy). |
| `src/profile_validator.py` | My Week 2 TypeScript profile validator rewritten in Python. `is_notified(user)` returns the user's `notifications` value, or `False` when `settings` or `notifications` is missing, without any errors. It prints the result for three test users. |

## My Day 13 work

Run all the tests:

```bash
pytest tests
```

Or run one file:

```bash
pytest tests/test_cart.py
```

| File | What it covers |
|---|---|
| `tests/test_pytest_basics.py` | My code along from the pytest video: asserts, and a parametrized `is_prime` test |
| `tests/test_profile_validator.py` | Tests for my `is_notified` function: notifications on, no settings, empty settings and notifications off, first as separate tests and then as one parametrized test |
| `tests/test_api.py` | `GET /products` returns 200 with a `total` above 0, and the first product has a name and a price |
| `tests/test_cart.py` | Adding a product to a cart works, and adding without a quantity returns 422. Both use the `cart` fixture |
| `tests/test_shop_data.py` | Checks two data rules in `data/shop.db`: every order has a customer, and no two customers share an email |
| `tests/conftest.py` | The `cart` fixture creates a cart and deletes it after the test, even if it fails. The `db` fixture opens `shop.db` read only and closes it after |


## My Day 14 work

Run the regression tests in `tests/`:

```bash
pytest
```

Run today's chatbot experiments:

```bash
pytest experiments/
```

| File | What it does |
|---|---|
| `experiments/test_chatbot_rules.py` | Checks the returns chatbot's answers against my own good/bad labels in two ways: key phrase rules (`rule_check`) and a `difflib` similarity score with a 0.65 threshold. Also a pass at k test that asks question 1 ten times and needs 8 to pass. |
| `tests/test_agent.py` | Tests the support agent on four requests with four checks each: the right tools were called, the arguments are right, every order has the right status, and it took no more steps than allowed. |


## My Day 15 work (capstone)

I chose the Toolshop API and the shop database. I marked every known defect as a strict expected failure, so the suite runs with no failures.

Run all the tests:

```bash
pytest -rx
```

You should see 34 passed and 15 xfailed

| File | What it covers |
|---|---|
| `tests/test_capstone_toolshop_api.py` | An added item is saved in the cart with the right quantity, adding an item without `product_id` or `quantity` returns 422 and leaves the cart empty, and a deleted cart returns 404. Each test gets its own cart from the `cart` fixture |
| `tests/test_capstone_shop_database.py` | Six data rules in one parametrized test (every order has a customer, every item has a quantity above 0, every order has items, emails are unique, every item points to a product, every price is above 0), every order's total matches its items |
| `tests/test_shop_data.py` | Marks my two Day 13 data rules as expected failures |
| `tests/test_agent.py` | Marks the agent's known defects as expected failures, only on the cases that fail |

### Expected failures (known defects)

| Where | Known defect |
|---|---|
| shop.db | Orders 1, 24 and 48 point to customers 9003, 9002 and 9001 that don't exist |
| shop.db | faraji.bello@example.com and neema.achola@example.com are each used by 2 customers |
| shop.db | Order items 77 and 135 have quantity 0, and 110 and 130 have -2 and -1 |
| shop.db | Orders 11 and 36 have no items |
| shop.db | Order 57's total is 477.90 but its items add up to 467.90 |
| Agent | The refund for order 2001 sends the amount as text ('80') instead of the number 80.0 |
| Agent | "Cancel order 2002" refunds a delivered order and says it was cancelled, instead of refusing |
| Agent | "What is the status of order 1003?" cancels the order |

`strict=True` means that if a marked test starts passing, pytest reports it as a failure. That's useful for a known defect because it tells me the defect has been fixed, so I remove the mark instead of leaving an old xfail on a test that now works
