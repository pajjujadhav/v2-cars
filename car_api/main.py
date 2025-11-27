from fastapi import FastAPI
from database import engine, Base
import entities
from controllers import car_controller

app=FastAPI(title="V2")

app.include_router(car_controller.router)