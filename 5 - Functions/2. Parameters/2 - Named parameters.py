def calculate_price(price, discount, 
                   unit="£", currency="(GBP)"):  
    savings = price * (discount / 100.0)
    result = price - savings
    return f"{unit}{result:.2f} {currency}"

print(calculate_price(unit="€", 
                        currency="(EUR)", 
                        price=5000, 
                        discount=25))

print(calculate_price(price=5000, discount=25))