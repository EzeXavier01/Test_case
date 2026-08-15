import pytest
from fastapi.testclient import TestClient
from app import app, simple_interest, compound_interest

client = TestClient(app)


def test_simple_interest_known_value():
    # P=1000, R=5%, T=2 years -> SI = 1000*5*2/100 = 100
    assert simple_interest(1000, 5, 2) == 100.0


def test_compound_interest_known_value():
    # P=1000, R=5%, T=2 years, compounded annually -> A = 1000*(1.05)^2 = 1102.50, interest = 102.50
    assert compound_interest(1000, 5, 2, n=1) == 102.50


def test_compound_beats_simple_interest_over_time():
    # a core financial fact: compound interest should always exceed simple interest
    # for the same P, R, T (T > 1), because compounding earns interest on interest
    si = simple_interest(1000, 5, 3)
    ci = compound_interest(1000, 5, 3)
    assert ci > si


def test_negative_principal_raises_error():
    with pytest.raises(ValueError):
        simple_interest(-100, 5, 2)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_simple_interest_endpoint():
    response = client.get("/simple-interest", params={"principal": 1000, "rate": 5, "years": 2})
    assert response.status_code == 200
    assert response.json() == {"interest": 100.0}


def test_simple_interest_endpoint_rejects_negative_input():
    response = client.get("/simple-interest", params={"principal": -1000, "rate": 5, "years": 2})
    assert response.status_code == 400


def test_compound_interest_with_semiannual_compounding():
    # P=1000, R=5%, T=2 years, compounded TWICE a year (n=2) -> interest should be 103.81, not 102.50
    assert compound_interest(1000, 5, 2, n=2) == 103.81
