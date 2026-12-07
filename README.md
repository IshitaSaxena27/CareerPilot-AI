# JobPilot AI — runnable starter

## Setup (Windows / VS Code)
1. Install Python 3.10+ and MySQL (optional for first run).
2. Open this folder in VS Code.
3. Run `python -m venv venv`
4. Activate: `venv\\Scripts\\activate`
5. Run `pip install -r requirements.txt`
6. Copy `.env.example` to `.env`.
7. Keep SQLite setting for the easiest first run, then run `python app.py`.
8. Open http://127.0.0.1:5000

Demo account: `demo@jobpilot.ai` / `Demo@123`

For MySQL, create `jobpilot_db` and set DATABASE_URL to:
`mysql+pymysql://root:YOUR_PASSWORD@localhost/jobpilot_db`

This MVP includes registration/login, PDF resume extraction, candidate profile, sample job catalogue, TF-IDF matching, skill gaps, and application tracking. The job records are samples, not live vacancies. External job-board connectors and stronger embeddings are the next phase.
