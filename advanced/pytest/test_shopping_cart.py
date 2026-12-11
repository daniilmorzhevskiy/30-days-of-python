import pytest
from shopping_cart import Cart


# ----- fixture: reusable setup -------------------------------------------------
@pytest.fixture
def cart():
    c = Cart()
    c.add("apple", qty=3, unit_price=0.50)
    c.add("bread", qty=1, unit_price=2.00)
    return c


def test_total(cart):
    assert cart.total() == pytest.approx(3.50)


# ----- parametrize: one body, many cases --------------------------------------
@pytest.mark.parametrize(
    "fraction, expected",
    [(0.0, 3.50), (0.5, 1.75), (1.0, 0.0)],
)
def test_apply_discount(cart, fraction, expected):
    assert cart.apply_discount(fraction) == pytest.approx(expected)


# ----- pytest.raises: asserting errors ----------------------------------------
def test_bad_quantity_raises():
    c = Cart()
    with pytest.raises(ValueError):
        c.add("x", qty=0, unit_price=1.0)


def test_bad_discount_raises(cart):
    with pytest.raises(ValueError):
        cart.apply_discount(1.5)


# ----- tmp_path: filesystem sandbox -------------------------------------------
def test_tmp_path_is_writable(tmp_path):
    f = tmp_path / "receipt.txt"
    f.write_text("apple x3")
    assert f.read_text() == "apple x3"


# ----- monkeypatch: replace behavior for a test -------------------------------
def test_monkeypatch_total(cart, monkeypatch):
    # Pretend a sale makes everything free, without changing the class.
    monkeypatch.setattr(cart, "total", lambda: 0.0)
    assert cart.apply_discount(0.0) == 0.0


# ----- markers: tag & select --------------------------------------------------
@pytest.mark.slow
def test_many_items_sum():
    c = Cart()
    for i in range(1000):
        c.add(f"item{i}", qty=1, unit_price=1.0)
    assert c.total() == 1000
