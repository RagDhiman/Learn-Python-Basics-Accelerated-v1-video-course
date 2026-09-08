current_temp = 31
summer_temp = 30
raining = True

if current_temp >= summer_temp and not raining:
    print("Today is a good day!")
    print("And it's not raining today!")

if current_temp < summer_temp or raining:
    print("Today is a cold day!")
    print("Or it's raining today!")

print("Good bye!")