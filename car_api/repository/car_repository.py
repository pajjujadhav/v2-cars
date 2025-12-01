from sqlalchemy.orm import Session
from entities.car import car

class CarRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def get_all(self, skip: int, limit: int):
        return self.db.query(car).offset(skip).limit(limit).all()
    
    def get_by_s_no(self,s_no:int):
         return self.db.query(car).filter(car.s_no == s_no).first()
    
    def create(self, car: car):
        self.db.add(car)
        self.db.commit()
        self.db.refresh(car)
        return car
    
    def update(self,s_no:int,data):
        car=self.get_by_s_no(s_no)
        if car:
            car.car_name=data.car_name
            car.manufactured_date=data.manufactured_date
            car.owner_name=data.owner_name
            car.price=data.price
            self.db.commit()
            self.db.refresh(car)
        return car
    
    def delete(self, s_no: int):
        car = self.get_by_s_no(s_no)
        if car:
            self.db.delete(car)
            self.db.commit()
        return car
    
            
