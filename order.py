def total(price: int, quantity: int, discount: int = 0) -> int:
    """Return the total in minor currency units, rounded down."""
    if price < 0 or quantity < 0:
        raise ValueError("price and quantity must be nonnegative")
    if not 0 <= discount <= 100:
        raise ValueError("discount must be between 0 and 100")
    return price * quantity * (100 - discount) // 100
