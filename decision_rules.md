# Decision Rules for Auditability and Transparency

This document records the decision logic used by the interview evaluation API in `main.py`.

## Purpose
The system decides the next interview action based on the candidate's current score, the current question number, and recent score history.

## Inputs
- `score`: current answer score (float)
- `question_number`: current question index (int)
- `max_questions`: maximum number of questions allowed (int)
- `score_history`: recent historical scores (list of floats, optional)

## Decision Rules

### Rule 1: Stop when the interview limit is reached
If `question_number >= max_questions`, return:
- action: `end_interview`
- reason: `Maximum questions reached`

This prevents the interview from continuing past the configured limit.

### Rule 2: Stop when recent performance is consistently low
The system builds a short history window using:
- the last two previous scores from `score_history`
- the current `score`

If there are at least 3 values in this window and every value is below 4, return:
- action: `end_interview`
- reason: `Consistently low scores`

This is the internal “poor performance” safeguard.

### Rule 3: Advance when the answer is strong
If `score >= 7`, return:
- action: `next_question`
- reason: `Strong answer, moving forward`

### Rule 4: Ask for more detail when the answer is moderate
If `score >= 4`, return:
- action: `follow_up`
- reason: `Answer needs more depth`

### Rule 5: Probe further when the answer is weak
If none of the above conditions apply, return:
- action: `follow_up`
- reason: `Weak answer, probing further`

## Audit Notes
- The rule thresholds are explicit in code and documented here for review.
- The decision is deterministic and based only on the input values listed above.
- This document should be updated if the thresholds or reasons change.
