def calculate_price(price, discount):  
    savings = price * (discount / 100)
    result = price - savings
    return result

print(calculate_price(50000, 25.5))
print(savings)
print(result)