# Interest Calculator API — CI/CD Teaching Demo

A deliberately tiny project built to demonstrate every stage of a CI/CD pipeline, hands-on.

## What each file is

- `app.py` — the app itself (2 functions, 2 endpoints — intentionally trivial)
- `test_app.py` — the test suite the pipeline runs
- `pyproject.toml` — tells Python how to package this into a distributable artifact
- `.github/workflows/ci-cd.yml` — the actual pipeline definition

## Run it yourself, stage by stage

```bash
pip install -r requirements.txt

# Stage B: Lint
ruff check .

# Stage C: Test
pytest test_app.py -v

# Stage D: Build
python -m build --wheel

# Stage E: Deploy (locally, as a smoke test)
pip install dist/*.whl
uvicorn app:app --reload
# then in another terminal: curl http://127.0.0.1:8000/health
```

## See it run on GitHub for real

1. Create a new empty repository on GitHub.
2. Push this folder to it:
   ```bash
   git init
   git add .
   git commit -m "Initial commit with CI/CD pipeline"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```
3. Go to the "Actions" tab on your GitHub repo. You'll see this exact pipeline running on
   GitHub's own servers — the same 5 stages you just watched run locally, now running for real
   on infrastructure you don't own or manage.
4. Try breaking a test on purpose, push again, and watch the run turn red. Then fix it and
   watch it turn green again.
