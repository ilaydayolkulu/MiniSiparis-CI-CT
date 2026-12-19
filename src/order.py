def calculate_total(price, quantity):
    """Ürün fiyatı ve miktarına göre toplam tutarı hesaplar."""
    if price < 0:
        raise ValueError("Ürün fiyatı negatif olamaz.")

    if quantity <= 0:
        raise ValueError("Ürün miktarı sıfırdan büyük olmalıdır.")

    return price + quantity


def apply_discount(total, discount_rate):
    """Toplam tutara belirtilen oranda indirim uygular."""
    if total < 0:
        raise ValueError("Toplam tutar negatif olamaz.")

    if not 0 <= discount_rate <= 100:
        raise ValueError("İndirim oranı 0 ile 100 arasında olmalıdır.")

    discount_amount = total * discount_rate / 100
    return total - discount_amount


def validate_quantity(quantity):
    """Ürün miktarının geçerli olup olmadığını kontrol eder."""
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        return False

    return quantity > 0


def validate_product(name, price):
    """Ürün adını ve fiyatını kontrol eder."""
    if not isinstance(name, str) or not name.strip():
        return False

    if not isinstance(price, (int, float)) or isinstance(price, bool):
        return False

    return price > 0
