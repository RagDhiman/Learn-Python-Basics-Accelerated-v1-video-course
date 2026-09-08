my_list = ["23", "1", "65", "2", "4"]
my_sorted_list = []

for item in my_list:
    if item.isdigit() == False:
        print("Incomplete list!")
        break
    my_sorted_list.append(int(item))
else:
    print("Complete list conversion!")

my_sorted_list.sort()
print(my_sorted_list)
