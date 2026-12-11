
from datetime import datetime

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
    license_plate = db.Column(db.String(20), unique=True, nullable=False)
    space_id = db.Column(db.Integer, db.ForeignKey('spaces.id'), nullable=True)
    arrival = db.Column(db.String())
    payment_status = db.Column(db.String(20), default='unpaid')


    def __repr__(self):
        return f'<Car {self.license_plate}>'

class Payments(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    car_id = db.Column(db.Integer, db.ForeignKey('cars.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.now)

def load_spaces():
    if Spaces.query.count() == 0:
        for i in range(5):
            for j in range(1,10):
                space = Spaces(space_number=f'{i}{j}')
                db.session.add(space)
        db.session.commit()