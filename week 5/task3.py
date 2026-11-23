#Your task is to write and test a function which takes three arguments (a year, a month, and a day of the month) and returns the corresponding day of the year, or returns None if any of the arguments is invalid.

def day_of_year(year, month, day):
    if any(type(value) is not int for value in (year, month, day)):
        return None
    if year < 1 or not 1 <= month <= 12:
        return None

    month_lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
        month_lengths[1] = 29

    if not 1 <= day <= month_lengths[month - 1]:
        return None

    return sum(month_lengths[:month - 1]) + day

loop = True

while loop:
    user_input = input("Enter a date in the format DD/MM/YYYY: ")
    try:
        day, month, year = map(int, user_input.split('/'))
        result = day_of_year(year, month, day)
        if result is not None:
            print(f"The date {day}/{month}/{year} is the {result} day of the year.")
            loop = False
        else:
            print("Invalid date. Please check the values you entered.")
    except ValueError:
        print("Please format input as DD/MM/YYYY")
