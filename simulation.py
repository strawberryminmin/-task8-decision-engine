from main import DecisionInput, decide_action

def simulate_interview(name, scores, max_questions=5):
    print(f"\n{'='*50}")
    print(f"Simulation: {name}")
    print(f"{'='*50}")
    
    history = []
    for i, score in enumerate(scores, start=1):
        data = DecisionInput(
            score=score,
            question_number=i,
            max_questions=max_questions,
            score_history=history.copy()
        )
        result = decide_action(data)
        print(f"Q{i} | Score: {score} → Action: {result.action} | {result.reason}")
        history.append(score)
        if result.action == "end_interview":
            print(">>> Interview ended early.")
            break

simulate_interview("Strong Candidate", [8, 9, 7, 8, 9])
simulate_interview("Average Candidate", [5, 6, 5, 7, 6])
simulate_interview("Poor Candidate",    [2, 1, 3, 2, 1])