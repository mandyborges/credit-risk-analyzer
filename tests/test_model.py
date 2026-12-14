import pytest
from src.model import generate_data, train, simulate


def test_reproducible():
    assert generate_data().equals(generate_data())
    assert set(generate_data()['default']) == {0, 1}


def test_metrics():
    _, data, m = train()
    assert len(data) == 2000
    assert m['matrix'].sum() == m['test_n'] == 500
    assert 0.5 < m['auc'] <= 1


def test_simulation():
    model, _, _ = train()
    low = simulate(model, 5000, 500, 0)
    high = simulate(model, 5000, 3500, 5)
    assert 0 <= low < high <= 1
    with pytest.raises(ValueError):
        simulate(model, 0, 0, 1)
