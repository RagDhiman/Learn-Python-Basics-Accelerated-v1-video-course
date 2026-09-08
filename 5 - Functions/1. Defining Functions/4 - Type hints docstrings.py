def calculate_price(price: float, discount: float) -> float:  
    """
    Calculates the remaining price after applying a percentage discount.
    """
    savings = price * (discount / 100.0)
    result = price - savings
    return result

help(calculate_price)