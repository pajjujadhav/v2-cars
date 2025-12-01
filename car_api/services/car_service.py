<<<<<<< HEAD
import logging
=======
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
from repository.car_repository import CarRepository
from entities.car import car
from models.car_model import CarCreate,CarUpdate
from sqlalchemy.orm import Session
from sqlalchemy import text

class CarService:
<<<<<<< HEAD
    def __init__(self, db: Session):
        self.db = CarRepository(db)
        self.logger = logging.getLogger("CarService")

    def list_car(self, skip: int, limit: int):
        return self.db.get_all(skip, limit)
    

    def get_by_s_no(self,s_no:int):
        return self.db.get_by_s_no(s_no)
    
    def add_car(self,data:CarCreate):
        self.logger.info(f"Adding new Car:{data.car_name}")
        new_car=car(
            car_name=data.car_name,
            price=data.price,
            owner_name=data.owner_name,
            manufactured_date=data.manufactured_date
        )
        return self.db.create(new_car)
    
    def update_car(self,s_no,data:CarUpdate):
        self.logger.info(f"Updating car ,s_no:{s_no}")
        return self.db.update(s_no,data)
    
    def delete_car(self, s_no):
        self.logger.warning(f"Deleting s_no: {s_no}")
        return self.db.delete(s_no)


        
=======
    def __init__(self,db:Session):
        self.db=db
        self.repo=CarRepository(db)

    def list_car(self,skip=0,limit=100):
        return self.db.get_all(skip,limit)
    
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
