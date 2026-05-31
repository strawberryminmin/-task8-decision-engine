from main import DecisionInput, decide_action

test_cases = [
    {
        "name": "High score → next question",
        "input": {"score": 8.5, "question_number": 1, "max_questions": 5, "score_history": []},
        "expected": "next_question"
    },
    {
        "name": "Medium score → follow up",
        "input": {"score": 5.0, "question_number": 2, "max_questions": 5, "score_history": [6.0]},
        "expected": "follow_up"
    },
    {
        "name": "3 bad scores → end interview",
        "input": {"score": 2.0, "question_number": 3, "max_questions": 5, "score_history": [1.5, 2.5]},
        "expected": "end_interview"
    },
    {
        "name": "Last question → end interview",
        "input": {"score": 9.0, "question_number": 5, "max_questions": 5, "score_history": []},
        "expected": "end_interview"
    },
    {
        "name": "One bad score (not consecutive) → follow up",
        "input": {"score": 3.0, "question_number": 2, "max_questions": 5, "score_history": [8.0]},
        "expected": "follow_up"
    },
]

print("Running tests...\n")
for test in test_cases:
    data = DecisionInput(**test["input"])
    result = decide_action(data)
    status = "✅ PASS" if result.action == test["expected"] else "❌ FAIL"
    print(f"{status} | {test['name']}")
    print(f"       Got: {result.action} | Reason: {result.reason}\n")