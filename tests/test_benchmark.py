import pytest

from algorithmic import benchmark as b


def test_run_and_report(tmp_path):
    rows = b.run(sizes=(20, 40), repeats=5)
    assert rows and all(r["repeats"] == 5 for r in rows)
    b.write_csv(rows, str(tmp_path / "r.csv"))
    assert "| algorithm |" in b.to_markdown(rows)


def test_too_few_repeats():
    with pytest.raises(ValueError):
        b.run(sizes=(10,), repeats=3)


def test_each_run_gets_independent_copy():
    seen = []

    def f(x):
        seen.append(id(x))
        x.append(0)

    data = [1, 2, 3]
    b.measure(f, data, 5)
    assert data == [1, 2, 3] and len(set(seen)) == 5
