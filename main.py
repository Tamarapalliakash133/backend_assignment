from fastapi import FastAPI

from app.database import Base, engine
from routes.enquiry import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Closira Backend Assignment",
    description="Enquiry handling workflow API"
)

app.include_router(router)