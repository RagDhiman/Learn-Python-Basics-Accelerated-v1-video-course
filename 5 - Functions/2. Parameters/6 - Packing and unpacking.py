# Packing parameters
def print_values(*args):
    print(type(args))
    for x in args:
        print(x)

print_values(25, 
             80.4, 
             67, 
             False, 
             2, 
             "Hello")