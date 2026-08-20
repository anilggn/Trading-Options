# Trading Intelligence Journal

A modular monolith foundation for an Indian multi-broker trading journal, analytics, risk, behavioural intelligence, investments, and tax-estimation platform.

## Phase 1 status
Implemented foundation documentation, FastAPI authentication, SQLAlchemy core models, Alembic migration baseline, responsive Next.js shell UI, Docker configuration, and tests.

## Local commands

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
PYTHONPATH=backend pytest backend/tests
cd backend && uvicorn app.main:app --reload
cd frontend && npm install && npm run dev
```
