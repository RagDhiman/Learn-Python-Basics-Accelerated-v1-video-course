# Unpacking parameters
def calculate_price(price, discount, output, 
                unit="£", currency="(GBP)"):  
    savings = price * (discount / 100.0)
    result = price - savings
    return output(unit, result, currency)

def format_money(unit, money, currency):
    return f"{unit}{money:.2f} {currency}"

my_list = [5000, 25, format_money]
print(calculate_price(*my_list))