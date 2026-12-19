import pytest

from src.order import (
    calculate_total,
    apply_discount,
    validate_quantity,
    validate_product
)


# CALCULATE TOTAL TESTLERİ

def test_calculate_total_success():
    assert calculate_total(100, 2) == 200


def test_calculate_total_zero_price():
    assert calculate_total(0, 2) == 0


def test_calculate_total_negative_price():
    with pytest.raises(ValueError):
        calculate_total(-100, 2)


def test_calculate_total_zero_quantity():
    with pytest.raises(ValueError):
        calculate_total(100, 0)


def test_calculate_total_negative_quantity():
    with pytest.raises(ValueError):
        calculate_total(100, -2)


# APPLY DISCOUNT TESTLERİ

def test_apply_discount_success():
    assert apply_discount(200, 10) == 180


def test_apply_discount_full_discount():
    assert apply_discount(200, 100) == 0


def test_apply_discount_zero_discount():
    assert apply_discount(200, 0) == 200


def test_apply_discount_invalid_rate():
    with pytest.raises(ValueError):
        apply_discount(200, 110)


def test_apply_discount_negative_rate():
    with pytest.raises(ValueError):
        apply_discount(200, -10)


# VALIDATE QUANTITY TESTLERİ

def test_validate_quantity_success():
    assert validate_quantity(5) is True


def test_validate_quantity_zero():
    assert validate_quantity(0) is False


def test_validate_quantity_negative():
    assert validate_quantity(-3) is False


def test_validate_quantity_text():
    assert validate_quantity("five") is False


def test_validate_quantity_float():
    assert validate_quantity(2.5) is False


# VALIDATE PRODUCT TESTLERİ

def test_validate_product_success():
    assert validate_product("Kahve", 100) is True


def test_validate_product_empty_name():
    assert validate_product("", 100) is False


def test_validate_product_whitespace_name():
    assert validate_product("   ", 100) is False


def test_validate_product_zero_price():
    assert validate_product("Kahve", 0) is False


def test_validate_product_negative_price():
    assert validate_product("Kahve", -50) is False


def test_validate_product_invalid_price():
    assert validate_product("Kahve", "yüz") is False
