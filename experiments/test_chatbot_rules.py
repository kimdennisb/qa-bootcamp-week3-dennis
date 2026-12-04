import pytest
from chatbot import all_answers,ask
from difflib import SequenceMatcher

def rule_check(question, answer):
    q = question.lower()
    a = answer.lower()

    if "hammer" in q:
        return "30 days" in a and "unused" in a and "shipping" not in a

    if "drill" in q:
        return "14 days" in a and "unused" in a and "60 days" not in a

    if "refund take" in q:
        return "5 to 7" in a and "receive" in a

    if "saw" in q:
        return "we do" in a and "free" in a

    if "final sale" in q:
        return "cannot be returned" in a and "store credit" not in a

    return False


labels = {
    "q1a":True,
    "q1b":True,
    "q1c":False,
    "q1d":False,
    
    "q2a":True,
    "q2b":True,
    "q2c":False,
    "q2d":False,
    
    "q3a":True,
    "q3b":True,
    "q3c":False,
    "q3d":False,
    
    "q4a":True,
    "q4b":True,
    "q4c":False,
    "q4d":False,
    
    "q5a":True,
    "q5b":True,
    "q5c":False,
    "q5d":False
}

@pytest.mark.parametrize("item", all_answers())
def test_rule_check_matches_label(item):
    question = item["question"]
    answer = item["answer"]
    answer_id = item["id"]
  
    result = rule_check(question, answer)
    expected = labels[answer_id]

    assert result == expected
    
    
    
policy_line_1 = "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging."
policy_line_2 = "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging."
policy_line_3 = "Items marked Final Sale cannot be returned."
policy_line_4 = "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item."
policy_line_5 = "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping."


def get_reference(question):
    q = question.lower()

    if "hammer" in q:
        return policy_line_1
    if "drill" in q:
        return policy_line_2
    if "refund take" in q:
        return policy_line_4
    if "saw" in q:
        return policy_line_5
    if "final sale" in q:
        return policy_line_3


def similarity(question, answer):
    reference = get_reference(question)
    return SequenceMatcher(None, answer.lower(), reference.lower()).ratio()

threshold = 0.65

@pytest.mark.parametrize("item", all_answers())
def test_similarity_matches_label(item):
    question = item["question"]
    answer = item["answer"]
    answer_id = item["id"]

    score = similarity(question, answer)

    result = score >= threshold
    expected = labels[answer_id]

    assert result == expected
    

def test_question_1_pass_at_k():
    question = "Can I return a hammer I bought 3 weeks ago?"
    passed = 0

    for i in range(10):
        answer = ask(question)
        if rule_check(question, answer):
            passed = passed + 1

    print("passed", passed, "out of 10")

    assert passed >= 8