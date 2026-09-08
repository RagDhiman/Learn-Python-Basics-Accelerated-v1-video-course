def calculate_price(price, discount):  
    savings = price * (discount / 100.0)
    result = price - savings
    return result
    savings = 0   # return exits function and this line is never run
    result = 0    # again this line is also not run

my_price = calculate_price(50000, 25.5)
print(my_price)
print(calculate_price(30000, 15.5))