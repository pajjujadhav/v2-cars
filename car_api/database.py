from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base


<<<<<<< HEAD
DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/car"
#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/collegoe_db"

engine = create_engine(DATABASE_URL)

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
=======
DATABASE_URL = "mysql+pymysql://root:password@localhost/car_database"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
>>>>>>> 7b8948b28c9f044a5f7a05783d964c66e158089a
