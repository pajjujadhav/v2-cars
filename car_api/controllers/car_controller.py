from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from models.car_model import CarCreate,CarOut,CarUpdate
from services.car_service import CarService
from utils.db_session import get_db

router=APIRouter(prefix="/Cars",tags=["Cars"])

@router.get("/",response_model=list[CarOut])
def list_car(skip:int=0,limit:int=100,db:Session=Depends(get_db)):
    service=CarService(db)
    return service.list_car(skip,limit)