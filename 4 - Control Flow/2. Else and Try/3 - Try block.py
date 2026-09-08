try:
    year = int(input("What is the year?: "))
    print(year)
except Exception as e:
    print(e)
    print(type(e))