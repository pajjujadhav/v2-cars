from sqlalchemy.orm import Session
from entities.car import car

class CarRepository:
    def __init__(self, db: Session):
        self.db = db
<<<<<<< HEAD
    
    def get_all(self, skip: int, limit: int):
        return self.db.query(car).offset(skip).limit(limit).all()
    
    def get_by_s_no(self,s_no:int):
         return self.db.query(car).filter(car.s_no == s_no).first()
=======

    def get_all(self, skip: int = 0, limit: int = 100):
        return self.db.query(car).offset(skip).limit(limit).all()
    
    def get_by_s_no(self, student_id: int):
        return self.db.query(car).filter(car.s_no == car.__annotations__).first()
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
    
    def create(self, car: car):
        self.db.add(car)
        self.db.commit()
        self.db.refresh(car)
        return car
    
<<<<<<< HEAD
    def update(self,s_no:int,data):
        car=self.get_by_s_no(s_no)
        if car:
            car.car_name=data.car_name
            car.manufactured_date=data.manufactured_date
            car.owner_name=data.owner_name
            car.price=data.price
=======
    def update(self, s_no: int, data):
        car = self.get_by_s_no(s_no)
        if car:
            car.car_name = data.car_name
            car.price = data.price
            car.manufactured_date = data.manufactured_date
            car.owner_name=data.owner_name
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
            self.db.commit()
            self.db.refresh(car)
        return car
    
    def delete(self, s_no: int):
        car = self.get_by_s_no(s_no)
        if car:
            self.db.delete(car)
            self.db.commit()
<<<<<<< HEAD
        return car
    
            
=======
        return car
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
