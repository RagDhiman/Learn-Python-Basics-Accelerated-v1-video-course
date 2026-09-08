attempt = 1

while attempt <= 3:
    try:
        year = int(input("What is the year?: "))
        print(year)
        print("Goodbye!")
        break
    except ValueError:
        print(f"Please enter a valid number! (Attempt {attempt} of 3)")
        attempt += 1
else:
    print("Too many invalid attempts. Exiting program.")