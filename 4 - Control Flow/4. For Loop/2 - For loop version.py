my_list = ["23", "1", "65", "12", "4"]
my_sorted_list = []

for item in my_list:
    my_sorted_list.append(int(item))

my_sorted_list.sort()
print(my_sorted_list)