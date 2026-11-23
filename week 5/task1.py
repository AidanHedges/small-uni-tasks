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

year = int(input("Enter a year to check if it's a leap year: "))
result = is_leap_year(year)
print(f"{year} is {'a leap year' if result else 'not a leap year'}.")
