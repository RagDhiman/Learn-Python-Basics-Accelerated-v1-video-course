current_temp = 31
summer_temp = 30
raining = False

if current_temp >= summer_temp:
    print("Today is a good day!")
    if not raining:
        print("And it's not raining today!")
        print("Better than a good day!")
        if current_temp >= 40:
            print("But remember to keey cool!")
            print("It is very hot!")
        if current_temp >= 45:
            print("Actually extremely hot!")
            print("Stay indoors!")

print("Goodbye!")