current_temp = 31
summer_temp = 30
raining = False

if raining:
    print("Not a great day!")
    print("It is raining!")
elif current_temp >= summer_temp:
    print("A great day!")
    print("It is warm!")
elif current_temp < summer_temp:
    print("Not a great day!")
    print("It is cold!")
else:
    print("What weather?")

print("Good bye!")