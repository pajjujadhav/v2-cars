from sqlalchemy.orm import Session
from entities.car import car

class CarRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100):
        return self.db.query(car).offset(skip).limit(limit).all()
    
    def get_by_s_no(self, student_id: int):
        return self.db.query(car).filter(car.s_no == car.__annotations__).first()
    
    def create(self, car: car):
        self.db.add(car)
        self.db.commit()
        self.db.refresh(car)
        return car
    
    def update(self, s_no: int, data):
        car = self.get_by_s_no(s_no)
        if car:
            car.car_name = data.car_name
            car.price = data.price
            car.manufactured_date = data.manufactured_date
            car.owner_name=data.owner_name
            self.db.commit()
            self.db.refresh(car)
        return car
    
    def delete(self, s_no: int):
        car = self.get_by_s_no(s_no)
        if car:
            self.db.delete(car)
            self.db.commit()
        return car