# Passing function as a parameter
def calculate_price(price, discount, output, 
                unit="£", currency="(GBP)"):  
    savings = price * (discount / 100.0)
    result = price - savings
    return output(unit, result, currency)

def format_money(unit, money, currency):
    return f"{unit}{money:.2f} {currency}"

print(calculate_price(5000, 25, format_money))