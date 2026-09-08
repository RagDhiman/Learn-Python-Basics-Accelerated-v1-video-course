try:
    year = int(input("What is the year?: "))
    print(year)
except ValueError:
    print("Please enter a number!")
finally:
    print("Good bye!")