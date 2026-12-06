def calculate_order_total_v2(price: float, quantity: int) -> float:
    """Calculate the total cost for a quantity of items.

    Args:
        price: Unit price of one item.
        quantity: Number of items.

    Returns:
        The total cost (price multiplied by quantity).
    """
    return price * quantity
