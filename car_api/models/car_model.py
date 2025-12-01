from pydantic import BaseModel
from datetime import date
from typing import Optional

class CarBase(BaseModel):
<<<<<<< HEAD
    car_name:str
    price:str
    owner_name:str 
    manufactured_date:date

class CarCreate(CarBase):
    pass

class CarUpdate(BaseModel):
    car_name:str
    price:str
    owner_name:str 
    manufactured_date:date

class CarOut(BaseModel):
    s_no:int
    car_name:str
    price:str
    owner_name:str 
    manufactured_date:date
=======
    Car_name:str
    price:str
    owner_name:str 
    mamifactured_date:date

class CarCreate(CarBase):
    pass 

class CarUpdate(BaseModel):
    Car_name:str
    price:str
    owner_name:str 
    mamifactured_date:date

class CarOut(BaseModel):
    s_no:int
    car_name:str
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
