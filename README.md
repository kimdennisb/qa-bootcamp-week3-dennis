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

Step 1: Add the README section. Paste this at the end of README.md:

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