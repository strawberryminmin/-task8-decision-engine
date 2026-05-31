from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class DecisionInput(BaseModel):
    score: float
    question_number: int
    max_questions: int
    score_history: Optional[List[float]] = None

class DecisionOutput(BaseModel):
    action: str
    reason: str

def decide_action(data: DecisionInput) -> DecisionOutput:
    score = data.score
    history = data.score_history or []

    if data.question_number >= data.max_questions:
        return DecisionOutput(action="end_interview", reason="Maximum questions reached")

    recent = history[-2:] + [score]
    if len(recent) >= 3 and all(s < 4 for s in recent):
        return DecisionOutput(action="end_interview", reason="Consistently low scores")

    if score >= 7:
        return DecisionOutput(action="next_question", reason="Strong answer, moving forward")

    if score >= 4:
        return DecisionOutput(action="follow_up", reason="Answer needs more depth")

    return DecisionOutput(action="follow_up", reason="Weak answer, probing further")


@app.get("/")
def read_root():
    return {"message": "API is running. Use POST /decide or visit /docs for API documentation."}


@app.post("/decide")
def make_decision(data: DecisionInput):
    return decide_action(data)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
