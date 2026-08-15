"""A deliberately tiny app — the point of this demo is the pipeline, not the app."""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Interest Calculator API")


def simple_interest(principal: float, rate: float, years: float) -> float:
    """SI = P x R x T / 100"""
    if principal < 0 or rate < 0 or years < 0:
        raise ValueError("principal, rate, and years must be non-negative")
    return round(principal * rate * years / 100, 2)


def compound_interest(principal: float, rate: float, years: float, n: int = 1) -> float:
    """A = P(1 + r/n)^(n*t), returns the interest earned (A - P), not the total amount."""
    if principal < 0 or rate < 0 or years < 0 or n <= 0:
        raise ValueError("principal, rate, years must be non-negative and n must be positive")
    amount = principal * (1 + (rate / 100) / n) ** (n * years)
    return round(amount - principal, 2)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/simple-interest")
def get_simple_interest(principal: float, rate: float, years: float):
    try:
        return {"interest": simple_interest(principal, rate, years)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/compound-interest")
def get_compound_interest(principal: float, rate: float, years: float, n: int = 1):
    try:
        return {"interest": compound_interest(principal, rate, years, n)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
