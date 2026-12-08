from fastapi import FastAPI

from database.session import database_router

app = FastAPI()

app.include_router(database_router)


