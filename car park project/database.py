from datetime import datetime
import math
import random
import string

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Spaces (db.Model):
    id = db.Column(db.Integer, primary_key=True)
    space_number = db.Column(db.String(10), unique=True, nullable=False)
    is_occupied = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Space {self.space_number}>'

class Cars(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    license_plate = db.Column(db.String(20), unique=False, nullable=False)
    vehicle_type = db.Column(db.String(20), nullable=True)
    space_id = db.Column(db.Integer, db.ForeignKey('spaces.id'), nullable=True)
    arrival = db.Column(db.String())
    payment_status = db.Column(db.String(20), default='unpaid')


    def __repr__(self):
        return f'<Car {self.license_plate}>'

class Recipts(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    car_id = db.Column(db.Integer, db.ForeignKey('cars.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    arrival_time = db.Column(db.String(), nullable=False)
    departure_time = db.Column(db.String(), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.now)

def load_spaces():
    if Spaces.query.count() == 0:
        for i in range(5):
            for j in range(1,10):
                space = Spaces(space_number=f'{i}{j}')
                db.session.add(space)
        db.session.flush()


#### pre written function to fill spaces with cars for testing purposes: found code online and dont fully understand it but it works so im happy with that.
# wont be used in production, just for testing purposes
    spaces = Spaces.query.all()
    if spaces and Cars.query.count() == 0:
        for space in spaces:
            space.is_occupied = False

        occupied_spaces = random.sample(spaces, math.ceil(len(spaces) * 0.9))
        existing_plates = set()
        arrival = datetime.now().strftime("%d-%m-%Y %H:%M")
        plate_characters = string.ascii_uppercase + string.digits

        for space in occupied_spaces:
            license_plate = ''.join(random.choices(plate_characters, k=7))
            while license_plate in existing_plates:
                license_plate = ''.join(random.choices(plate_characters, k=7))
            existing_plates.add(license_plate)

            car = Cars(
                license_plate=license_plate,
                space_id=space.id,
                arrival=arrival,
                vehicle_type=random.choice(['car', 'van', 'motorcycle'])
            )
            space.is_occupied = True
            db.session.add(car)

    db.session.commit()


