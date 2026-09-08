# Global variables - Constant global naming
DISCOUNT = 25.5

# Global variables - Non-constant global naming
my_discount = 25.5

# Global variables - Module private global naming
_my_discount = 25.5

def calculate_price(price):  
    savings = price * (DISCOUNT / 100)
    result = price - savings
    return result

print(calculate_price(5000))
print(DISCOUNT)