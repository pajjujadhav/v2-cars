from pydantic import BaseModel
from datetime import date
from typing import Optional

class CarBase(BaseModel):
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
