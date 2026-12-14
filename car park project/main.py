from datetime import datetime
from pathlib import Path

from database import *
from flask import Flask

from sqlalchemy import func


from database import db



app = Flask(__name__)

app.config['SECRET_KEY'] = 'secret_key'

database_path = Path(__file__).resolve().with_name("database.db")
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{database_path.as_posix()}"

db.init_app(app)

DATE_FORMAT = "%d-%m-%Y"
DATETIME_FORMAT = f"{DATE_FORMAT} %H:%M"
DATE_FORMAT_LABEL = "DD-MM-YYYY"
LEGACY_DATETIME_FORMAT = "%Y-%m-%d %H:%M"
TERMINAL_INDENT = "    "


with app.app_context():
    db.create_all()
    load_spaces()


def park_car():
    license_plate = input(f"{TERMINAL_INDENT}Enter the license plate number: ")
    vehicle_type = input(f"{TERMINAL_INDENT}Enter the vehicle type: ")
    if not license_plate:
        print(f"{TERMINAL_INDENT}License plate number cannot be empty. Please try again.")
        park_car()
        return
    existing_car = Cars.query.filter_by(license_plate=license_plate).first()
    if existing_car and existing_car.space_id is not None:
        print(f"{TERMINAL_INDENT}Car with this license plate is already parked.")
        return
    available_space = Spaces.query.filter_by(is_occupied=False).first()
    if available_space:
        print(f"{TERMINAL_INDENT}You may park in space number: {available_space.space_number}")
        print(f"{TERMINAL_INDENT}This will cost you £8 for the first hour and £2 for every additional hour.")
        user_input = input(f"{TERMINAL_INDENT}Do you want to proceed with parking? [Y/N]: ").capitalize()
        print(f"{TERMINAL_INDENT}***Parking gate opens ***")
        if user_input.upper() == 'Y':
            arrival_time = input(f"{TERMINAL_INDENT}Enter the arrival date and time (DD-MM-YYYY HH:MM): ") # this is used for testing purposes
            # this input isnt validated as tests will not enter invalid inputs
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
    car = Cars.query.filter_by(license_plate=license_plate).first()
    if car:
        print(f"{TERMINAL_INDENT}Car with license plate {license_plate} is parked in space {car.space_id}.")
        departure_time = input(f"{TERMINAL_INDENT}Enter the departure date and time (DD-MM-YYYY HH:MM): ") # this is used for testing purposes
        # this input isnt validated as tests will not enter invalid inputs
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
        complete_hours = int(duration.total_seconds() // 3600)
        cost = 8 + max(0, complete_hours - 1) * 2
        print(f"{TERMINAL_INDENT}Parking duration: {duration}.")
        print(f"{TERMINAL_INDENT}The total cost for parking is: £{cost}")
        user_input = input(f"{TERMINAL_INDENT}Do you want to proceed with payment? [Y/N]: ").capitalize()
        if user_input == 'Y':
            space = db.session.get(Spaces, car.space_id)
            if space is None:
                print(f"{TERMINAL_INDENT}The car's parking space could not be found.")
                return
            space.is_occupied = False
            car.space_id = None
            car.payment_status = "paid"
            car.arrival = arrival_time.strftime(DATETIME_FORMAT)
            print(f"{TERMINAL_INDENT}***Parking gate opens ***")

            payment = Payments(car_id=car.id, amount=cost, timestamp=departure_time)
            db.session.add(payment)
            db.session.commit()
            print(f"{TERMINAL_INDENT}Car with license plate {license_plate} has been removed from space {space.space_number}, costing £{cost}. Payment recorded.")
        else:
            print(f"{TERMINAL_INDENT}Payment cancelled.")
    else:
        print(f"{TERMINAL_INDENT}Car not found.")


def view_available_spaces():
    available_spaces = Spaces.query.filter_by(is_occupied=False).all()
    if available_spaces:
        print(f"{TERMINAL_INDENT}Available spaces:")
        for space in available_spaces:
            print(f"{TERMINAL_INDENT * 2}Space number: {space.space_number}")
    else:
        print(f"{TERMINAL_INDENT}No available spaces.")

def view_daily_report():
    day = input(f"{TERMINAL_INDENT}Enter the date for the report ({DATE_FORMAT_LABEL}): ")
    try:
        report_date = datetime.strptime(day, DATE_FORMAT).date()
    except ValueError:
        print(f"{TERMINAL_INDENT}Invalid date format. Please use DD-MM-YYYY.")
        return

    db.session.expire_all()  # Clear the session to ensure fresh data is fetched
    daily_payments = Payments.query.filter(func.date(Payments.timestamp) == report_date).all()
    total_revenue = sum(payment.amount for payment in daily_payments)

    print(f"{TERMINAL_INDENT}Daily Report for {report_date.strftime(DATE_FORMAT)}:")
    print(f"{TERMINAL_INDENT}Total revenue: £{total_revenue}")
    for payment in daily_payments:
        print(f"{TERMINAL_INDENT * 2}Car ID: {payment.car_id}, Amount: £{payment.amount}")

with app.app_context():
    function = True

    while function == True:
        print("\nCAR PARK MANAGEMENT SYSTEM")
        print(f"{TERMINAL_INDENT}1. Park a car")
        print(f"{TERMINAL_INDENT}2. Remove a car")
        print(f"{TERMINAL_INDENT}3. View available spaces")
        print(f"{TERMINAL_INDENT}4. View Daily Report")
        print(f"{TERMINAL_INDENT}5. Exit")

        choice = input(f"\n{TERMINAL_INDENT}Enter your choice (1-5): ")
        if choice == '1':
            park_car()
        elif choice == '2':
            remove_car()
        elif choice == '3':
            view_available_spaces()
        elif choice == '4':
            view_daily_report()
        elif choice == '5':
            print(f"{TERMINAL_INDENT}Exiting the system.")
            function = False
        else:
            print(f"{TERMINAL_INDENT}Invalid choice. Please try again.")