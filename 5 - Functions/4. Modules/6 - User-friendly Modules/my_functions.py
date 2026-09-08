"""
my_functions.py
A collection of utilities for price calculations 
and currency formatting.
"""

def calculate_price(
    price: float, 
    discount: float, 
    output, 
    unit: str = "£", 
    currency: str = "(GBP)"
) -> str:
    """Calculates the discounted price and returns it 
    in a formatted string."""
    savings = price * (discount / 100.0)
    result = price - savings
    return output(unit, result, currency)

def print_money(unit: str, amount: float, currency: str
                ) -> str:
    """Formats a numeric value into a standard 
    currency string."""
    return f"{unit}{amount:.2f} {currency}"

def print_values(*args: Any) -> None:
    """Prints all provided arguments to the console."""
    for item in args:
        print(item)

if __name__ == "__main__":
    # Example usage for testing purposes
    total = calculate_price(100.0, 20.0, print_money)
    print_values("Calculation Complete:", total)