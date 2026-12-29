from fastapi import FastAPI

from database.router import database_router

app = FastAPI()


app.include_router(database_router)


