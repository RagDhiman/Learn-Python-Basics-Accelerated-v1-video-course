# Forcing named parameters using an asterisk
def calculate_price(*,price, discount, 
                   unit="£", currency="(GBP)"):  
    savings = price * (discount / 100.0)
    result = price - savings
    return f"{unit}{result:.2f} {currency}"

print(calculate_price(price=50000, discount=25.5))

print(calculate_price(50000, 25.5))