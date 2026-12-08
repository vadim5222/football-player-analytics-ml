from fastapi import FastAPI

from database.session import database_router

from auth.router import auth_router

app = FastAPI()

app.include_router(database_router)
app.include_router(auth_router)


