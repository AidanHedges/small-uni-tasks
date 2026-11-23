# How many days: writing and using your own functions
# Your task is to write and test a function which takes two arguments (a year and a month) and returns the number of days for the given year-month pair (while only February is sensitive to the year value, your function should be universal).

def is_leap_year(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False

def days_in_month(year, month):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        if is_leap_year(year):
            return 29
        else:
            return 28
    else:
        return False

loop = True
while loop:
    user_input = input("Enter a month and year [MM/YYYY]: ")
    try:
        month, year = map(int, user_input.split('/'))

        days = days_in_month(year, month)
        if days:
            print(f"There are {days} days in {month}/{year}.")
            loop = False
        else:
            print("Invalid month. Please enter a month between 01 and 12.")

    except:
        print("Please format input as MM/YYYY")
