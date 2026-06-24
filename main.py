from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from database import Base, engine
from models.user import User
from database import get_db
from routers.users import router



Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)



