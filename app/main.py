from fastapi import FastAPI
from app.db import Base, engine
from app.api.operators import router as operators_router
from app.api.sources import router as sources_router
from app.api.contacts import router as contacts_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(operators_router)
app.include_router(sources_router)
app.include_router(contacts_router)

