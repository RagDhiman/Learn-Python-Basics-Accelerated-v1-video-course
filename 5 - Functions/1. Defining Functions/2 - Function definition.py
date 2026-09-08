def calculate_price(price, discount):  
    savings = price * (discount / 100.0)
    result = price - savings
    print(result)

calculate_price(50000, 25.5)
calculate_price(10000, 15.5)