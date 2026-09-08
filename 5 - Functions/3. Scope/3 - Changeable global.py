my_discount = 25.5

def set_discount(discount):
    global my_discount
    my_discount = discount
    print(my_discount)

set_discount(100)

print(my_discount)