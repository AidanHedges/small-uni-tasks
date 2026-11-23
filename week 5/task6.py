#Create a function that prints formatted flight information

def flight_info(flight_no, origin, destination, duration):
    print(f"Flight Number {flight_no} will depart from {origin} arriving at {destination} after approximately {duration} hours.")

number = input("Enter the flight number: ")
origin = input("Enter the origin airport: ")
destination = input("Enter the destination airport: ")
duration = float(input("Enter the flight duration in hours: "))

flight_info(number, origin, destination, duration)