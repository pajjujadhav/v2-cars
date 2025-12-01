from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
<<<<<<< HEAD
from models.car_model import CarCreate,CarOut,CarUpdate,CarBase
=======
from models.car_model import CarCreate,CarOut,CarUpdate
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
from services.car_service import CarService
from utils.db_session import get_db

router=APIRouter(prefix="/Cars",tags=["Cars"])

@router.get("/",response_model=list[CarOut])
def list_car(skip:int=0,limit:int=100,db:Session=Depends(get_db)):
    service=CarService(db)
<<<<<<< HEAD
    return service.list_car(skip,limit)

@router.get("/{s_no}", response_model=CarOut)
def get_by_s_no(s_no: int, db: Session = Depends(get_db)):
    Car = CarService(db).get_by_s_no(s_no)
    if not Car:
        raise HTTPException(status_code=404, detail="Car not found")
    return Car

@router.post("/",response_model=CarOut )
def add_car(data:CarCreate,db:Session=Depends(get_db)):
    return CarService(db).add_car(data)

@router.put("/{s_no}",response_model=CarOut)
def update_car(s_no:int,data:CarUpdate,db:Session=Depends(get_db)):
    car=CarService(db).update_car(s_no,data)
    if not car:
        return HTTPException(status_code=404,detail="Car is not avialable")
    return car

@router.delete("/{s_no}")
def delete_car(s_no: int, db: Session = Depends(get_db)):
    deleted = CarService(db).delete_car(s_no)
    if not deleted:
        raise HTTPException(status_code=404, detail="Car not found")
    return {"message": "Car deleted successfully"}

=======
    return service.list_car(skip,limit)
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
