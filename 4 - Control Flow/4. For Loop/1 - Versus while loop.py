my_list = ["23", "1", "65", "12", "4"]
my_sorted_list = []

x = 0
while x < len(my_list):  
    my_sorted_list.append(int(my_list[x]))
    x += 1

my_sorted_list.sort()
print(my_sorted_list)