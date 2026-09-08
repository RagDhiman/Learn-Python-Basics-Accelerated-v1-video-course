# my functions

def calculate_price(price, discount, output, 
                unit="£", currency="(GBP)"):
    savings = price * (discount / 100.0)
    result = price - savings
    return output(unit, result, currency)

def print_money(unit, money, currency):
    return f"{unit}{money:.2f} {currency}"

def print_values(*args):
    for x in args:
        print(x)

# my app code
        
print(calculate_price(50000,
                      25.5,
                      print_money))