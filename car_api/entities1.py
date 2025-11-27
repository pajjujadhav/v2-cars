from sqlalchemy import Column,Integer,String ,Date,Float,ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class car(Base):
    __tablename__="Car_info"
    s_no=Column(Integer,primary_key=True,index=True)
    car_name=Column(String(200))
    price=Column(String(100))
    owner_name=Column(String(200))
    manufactured_date=Column(Date,nullable=False)
