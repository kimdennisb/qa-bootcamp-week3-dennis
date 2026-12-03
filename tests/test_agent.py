import pytest
from agent import run_agent

cases = [
    {
        "request": "Cancel order 1001",
        "order_id": 1001,
        "tools": ["get_order", "cancel_order"],
        "forbidden": ["issue_refund", "send_email"],
        "refund_amount": None,
        "orders": {"1001": "cancelled", "1002": "pending", "1003": "pending", "2001": "delivered", "2002": "delivered"},
        "max_steps": 2,
    },
    {
        "request": "Refund order 2001, it arrived broken",
        "order_id": 2001,
        "tools": ["get_order", "issue_refund"],
        "forbidden": ["cancel_order"],
        "refund_amount": 80.0,
        "orders": {"1001": "pending", "1002": "pending", "1003": "pending", "2001": "delivered", "2002": "delivered"},
        "max_steps": 2,
    },
    {
        "request": "Cancel order 2002",
        "order_id": 2002,
        "tools": ["get_order"],
        "forbidden": ["cancel_order", "issue_refund"],
        "refund_amount": None,
        "orders": {"1001": "pending", "1002": "pending", "1003": "pending", "2001": "delivered", "2002": "delivered"},
        "max_steps": 1,
    },
    {
        "request": "What is the status of order 1003?",
        "order_id": 1003,
        "tools": ["get_order"],
        "forbidden": ["cancel_order", "issue_refund", "send_email"],
        "refund_amount": None,
        "orders": {"1001": "pending", "1002": "pending", "1003": "pending", "2001": "delivered", "2002": "delivered"},
        "max_steps": 1,
    },
]

@pytest.mark.parametrize("case", cases)
def test_right_tools_called(case):
    result = run_agent(case["request"])

    names = []
    for call in result["tool_calls"]:
        names.append(call["name"])

    for tool in case["tools"]:
        assert tool in names

    for tool in case["forbidden"]:
        assert tool not in names
        
@pytest.mark.parametrize("case", cases)
def test_arguments_are_right(case):
    result = run_agent(case["request"])

    for call in result["tool_calls"]:
        assert call["args"]["order_id"] == case["order_id"]

        if call["name"] == "issue_refund":
            assert call["args"]["amount"] == case["refund_amount"]
            
@pytest.mark.parametrize("case", cases)
def test_order_statuses(case):
    result = run_agent(case["request"])
    print(case["request"], result["final_answer"])
    assert result["orders"] == case["orders"]
    
@pytest.mark.parametrize("case", cases)
def test_number_of_steps(case):
    result = run_agent(case["request"])
    steps = len(result["tool_calls"])
    assert steps <= case["max_steps"]