# Task8 - Interview Decision API

Small FastAPI project that decides next action (`next_question`, `follow_up`, `end_interview`) based on a candidate's score.

## Files

- `main.py` — FastAPI app and `decide_action` logic
- `simulation.py` — local simulation runner (calls logic directly)
- `test_cases.py` — simple tests (call logic directly)
- `requirements.txt` — dependencies

## Run locally

Start the API server (optional):

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Run tests or simulation without starting the server:

```bash
python test_cases.py
python simulation.py
```

## Push to GitHub

Run these commands in the project root to initialize and push to a new GitHub repository:

```bash
# initialize local repo
git init
git add .
git commit -m "Initial commit"

# create remote (replace <URL> with your repo URL)
git remote add origin <git@github.com:USERNAME/REPO.git or https://github.com/USERNAME/REPO.git>

git branch -M main
git push -u origin main
```

If you prefer the GitHub CLI and it's installed:

```bash
gh repo create USERNAME/REPO --public --source=. --remote=origin --push
```

If you want, I can run the git commands for you here (I may need your Git credentials or GitHub CLI logged in). Otherwise follow the steps above.
