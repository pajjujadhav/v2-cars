from repository.car_repository import CarRepository
from entities.car import car
from models.car_model import CarCreate,CarUpdate
from sqlalchemy.orm import Session
from sqlalchemy import text

class CarService:
    def __init__(self,db:Session):
        self.db=db
        self.repo=CarRepository(db)

    def list_car(self,skip=0,limit=100):
        return self.db.get_all(skip,limit)
    