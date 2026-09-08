DISCOUNT = 25.5

def calculate_price(price):  
    savings = price * (DISCOUNT / 100)
    result = price - savings
    return result

print(calculate_price(5000))
print(DISCOUNT)