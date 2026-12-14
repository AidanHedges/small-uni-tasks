from datetime import datetime
from math import ceil
from pathlib import Path

from database import *
from flask import Flask

from database import db


##setting up flask app and database
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key'
database_path = Path(__file__).resolve().with_name("database.db")
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{database_path.as_posix()}"
db.init_app(app)

## variables for formatting and indentation
DATE_FORMAT = "%d-%m-%Y"
DATETIME_FORMAT = f"{DATE_FORMAT} %H:%M"
DATE_FORMAT_LABEL = "DD-MM-YYYY"
LEGACY_DATETIME_FORMAT = "%Y-%m-%d %H:%M"
TERMINAL_INDENT = "    "

active_vehicles = {}
completed_transactions = []
spaces = []
vehicle_types = ["Car", "Motorcycle","Bike", "Van", "Truck"] # list of accepted vehicle types, can be expanded if needed
# function for refreshing the available spaces as is done multiple times
def refresh_spaces():
    spaces[:] = [
        {
            "id": space.id,
            "space_number": space.space_number,
            "is_occupied": space.is_occupied,
        }
        for space in Spaces.query.all()
    ]

# creating and loading database
with app.app_context():
    db.create_all()
    load_spaces()

#Loads currently parked vehicles from database into active_vehicles for qucik access
    for car in Cars.query.filter(Cars.space_id.is_not(None)).all():
        active_vehicles[car.license_plate] = {
            "id": car.id,
            "space_id": car.space_id,
            "space_number": Spaces.query.get(car.space_id).space_number if car.space_id else None,
            "arrival": car.arrival,
            "vehicle_type": car.vehicle_type,
        }


#loads completed transactions from database into completed_transactions for quick access
    for receipt, license_plate in (
        db.session.query(Recipts, Cars.license_plate)
        .join(Cars, Recipts.car_id == Cars.id)
        .all()
    ):
        completed_transactions.append({
            "car_id": receipt.car_id,
            "license_plate": license_plate,
            "amount": receipt.amount,
            "arrival_time": receipt.arrival_time,
            "departure_time": receipt.departure_time,
            "timestamp": receipt.timestamp,
        })

    refresh_spaces()



def park_car():
    license_plate = input(f"{TERMINAL_INDENT}Enter the license plate number: ").upper()
    if not license_plate.isalnum() or len(license_plate) == 0  or len(license_plate) > 8:
        print(f"{TERMINAL_INDENT}License plate number must be alphanumeric and between 1 and 8 characters long. Please try again.")
        park_car()
        return
    vehicle_type = input(f"{TERMINAL_INDENT}Enter the vehicle type: ").title()
    if vehicle_type not in vehicle_types:
        print(f"{TERMINAL_INDENT}Invalid vehicle type. Please choose from: {', '.join(vehicle_types)}")
        park_car()
        return
    if not license_plate:
        print(f"{TERMINAL_INDENT}License plate number cannot be empty. Please try again.")
        park_car()
        return
    if license_plate in active_vehicles:
        print(f"{TERMINAL_INDENT}Car with this license plate is already parked.")
        return
    existing_car = Cars.query.filter_by(license_plate=license_plate).first()
    available_space = Spaces.query.filter_by(is_occupied=False).first()
    if available_space:
        print(f"{TERMINAL_INDENT}You may park in space number: {available_space.space_number}")
        print(f"{TERMINAL_INDENT}This will cost you £8 for the first hour and £2 for every additional hour.")
        user_input = input(f"{TERMINAL_INDENT}Do you want to proceed with parking? [Y/N]: ").capitalize()
        if user_input.upper() == 'Y':
            arrival_time = input(f"{TERMINAL_INDENT}Enter the arrival date and time (DD-MM-YYYY HH:MM): ") # this is used for testing purposes
            
            #arrival_time = datetime.now().strftime(DATETIME_FORMAT) # this line will be used in production
            try:
                arrival_time = datetime.strptime(arrival_time, DATETIME_FORMAT)
            except ValueError:
                print(f"{TERMINAL_INDENT}Invalid date and time. Use DD-MM-YYYY HH:MM.")
                return
            if existing_car:
                car = existing_car
                car.space_id = available_space.id
                car.arrival = arrival_time.strftime(DATETIME_FORMAT)
                car.payment_status = "unpaid"
            else:
                car = Cars(
                    license_plate=license_plate,
                    space_id=available_space.id,
                    arrival=arrival_time.strftime(DATETIME_FORMAT),
                    vehicle_type=vehicle_type
                )
                db.session.add(car)
            available_space.is_occupied = True
            db.session.commit()
            refresh_spaces()
            active_vehicles[license_plate] = {
                "id": car.id,
                "space_id": car.space_id,
                "arrival": car.arrival,
                "vehicle_type": car.vehicle_type,
            }
            print(f"{TERMINAL_INDENT}***Parking gate opens ***")
            print(f"{TERMINAL_INDENT}Car with license plate {license_plate} parked in space {available_space.space_number} at {arrival_time}.")

        elif user_input.upper() == 'N':
            print(f"{TERMINAL_INDENT}Parking cancelled.")

        else:
            print(f"{TERMINAL_INDENT}Invalid input. Please try again.")
            park_car()
    else:
        print(f"{TERMINAL_INDENT}No available spaces.")


def remove_car():
    license_plate = input(f"{TERMINAL_INDENT}Enter the license plate number of the car to remove: ")
    active_vehicle = active_vehicles.get(license_plate)
    car = db.session.get(Cars, active_vehicle["id"]) if active_vehicle else None
    if car:
        print(f"{TERMINAL_INDENT}Car with license plate {license_plate} is parked in space {car.space_id}.")
        departure_time = input(f"{TERMINAL_INDENT}Enter the departure date and time (DD-MM-YYYY HH:MM): ") # this is used for testing purposes
        #
        #departure_time = datetime.now().strftime(DATETIME_FORMAT) # this line will be used in production
        try:
            departure_time = datetime.strptime(departure_time, DATETIME_FORMAT)
            try:
                arrival_time = datetime.strptime(car.arrival, DATETIME_FORMAT)
            except ValueError:
                arrival_time = datetime.strptime(car.arrival, LEGACY_DATETIME_FORMAT)
        except (TypeError, ValueError):
            print(f"{TERMINAL_INDENT}Invalid date and time, or the saved arrival has no date. Use DD-MM-YYYY HH:MM.")
            return
        duration = departure_time - arrival_time
        
        if duration.total_seconds() < 0:
            print(f"{TERMINAL_INDENT}Departure cannot be before arrival.")
            return
        billable_hours = ceil(duration.total_seconds() / 3600)
        cost = 8 + max(0, billable_hours - 1) * 2
        print(f"{TERMINAL_INDENT}Parking duration: {duration}.")
        print(f"{TERMINAL_INDENT}The total cost for parking is: £{cost}")
        user_input = input(f"{TERMINAL_INDENT}Do you want to proceed with payment? [Y/N]: ").capitalize()
        flag = True
        while flag == True:
            if user_input == 'Y':
                flag = False
                space = db.session.get(Spaces, car.space_id)
                if space is None:
                    print(f"{TERMINAL_INDENT}The car's parking space could not be found.")
                    return
                space.is_occupied = False
                car.space_id = None
                car.payment_status = "paid"
                car.arrival = arrival_time.strftime(DATETIME_FORMAT)
                print(f"{TERMINAL_INDENT}***Parking gate opens ***")

                payment = Recipts(car_id=car.id, amount=cost, timestamp=datetime.now(), arrival_time=arrival_time.strftime(DATETIME_FORMAT), departure_time=departure_time.strftime(DATETIME_FORMAT))
                db.session.add(payment)
                db.session.commit()
                refresh_spaces()
                active_vehicles.pop(license_plate)
                completed_transactions.append({
                    "car_id": car.id,
                    "license_plate": license_plate,
                    "amount": payment.amount,
                    "arrival_time": payment.arrival_time,
                    "departure_time": payment.departure_time,
                    "timestamp": payment.timestamp,
                })
                print(f"{TERMINAL_INDENT}Car with license plate {license_plate} has been removed from space {space.space_number}, costing £{cost}. Payment recorded.")
            
            elif user_input == 'N':
                flag = False
                print(f"{TERMINAL_INDENT}Payment cancelled. Car remains parked.")

            else:
                print(f"{TERMINAL_INDENT}Invalid input. Please try again.")
    else:
        print(f"{TERMINAL_INDENT}Car not found.")


def view_available_spaces():
    for space in spaces:
        if not space["is_occupied"]:
            print(f"{TERMINAL_INDENT}Space number: {space['space_number']} is available.")



def view_occupancy():
    if active_vehicles:
        print(f"{TERMINAL_INDENT}Currently occupied spaces:")
        for space in active_vehicles.values():
            space_number = Spaces.query.get(space["space_id"]).space_number if space["space_id"] else "Unknown"
            print(f"{TERMINAL_INDENT * 2}Space number: {space_number}, License plate: {list(active_vehicles.keys())[list(active_vehicles.values()).index(space)]}, Arrival: {space['arrival']}, Vehicle type: {space['vehicle_type']}")
    else:
        print(f"{TERMINAL_INDENT}No occupied spaces.")

def view_daily_report():
    day = input(f"{TERMINAL_INDENT}Enter the date for the report ({DATE_FORMAT_LABEL}): ")
    try:
        report_date = datetime.strptime(day, DATE_FORMAT).date()
    except ValueError:
        print(f"{TERMINAL_INDENT}Invalid date format. Please use DD-MM-YYYY.")
        return

    daily_payments = [
        transaction
        for transaction in completed_transactions
        if transaction["timestamp"].date() == report_date
    ]
    total_revenue = sum(transaction["amount"] for transaction in daily_payments)
    average_duration = None
    if daily_payments:
        total_duration = sum(
            (
                datetime.strptime(transaction["departure_time"], DATETIME_FORMAT)
                - datetime.strptime(transaction["arrival_time"], DATETIME_FORMAT)
            ).total_seconds()
            for transaction in daily_payments
        )
        average_duration = total_duration / len(daily_payments)
        average_duration_hours = int(average_duration // 3600)
        average_duration_minutes = int((average_duration % 3600) // 60)
        print(f"{TERMINAL_INDENT}Average parking duration: {average_duration_hours} hours and {average_duration_minutes} minutes.")

    print(f"{TERMINAL_INDENT}Daily Report for {report_date.strftime(DATE_FORMAT)}:")
    print(f"{TERMINAL_INDENT}Total revenue: £{total_revenue}")
    for transaction in daily_payments:
        print(
            f"{TERMINAL_INDENT * 2}Car: {transaction['license_plate']}, "
            f"Amount: £{transaction['amount']}"
        )

with app.app_context():
    function = True

    while function == True:
        print("\nCAR PARK MANAGEMENT SYSTEM")
        print(f"{TERMINAL_INDENT}1. Park a car")
        print(f"{TERMINAL_INDENT}2. Remove a car")
        print(f"{TERMINAL_INDENT}3. View available spaces")
        print(f"{TERMINAL_INDENT}4. View Occupancy")
        print(f"{TERMINAL_INDENT}5. View Daily Report")
        print(f"{TERMINAL_INDENT}6. Exit")

        choice = input(f"\n{TERMINAL_INDENT}Enter your choice (1-6): ")
        if choice == '1':
            park_car()
        elif choice == '2':
            remove_car()
        elif choice == '3':
            view_available_spaces()
        elif choice == '4':
            view_occupancy()
        elif choice == '5':
            view_daily_report()
        elif choice == '6':
            print(f"{TERMINAL_INDENT}Exiting the system.")
            function = False
        else:
            print(f"{TERMINAL_INDENT}Invalid choice. Please try again.")