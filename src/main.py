from typing import Union
from fastapi import FastAPI
from src.application_logger import ApplicationLogger
from src.controllers.user_controller import UserController

app = FastAPI()
logger = ApplicationLogger().get_logger("main")
controller = UserController()

@app.post("/users/register")
def register_user(user: Union[dict, None] = None):
    logger.info("Main - Register User Endpoint")
    return controller.register_user(user)

@app.get("/users")
def get_all_users():
    logger.info("Main - Get All Users Endpoint")
    return controller.get_all_users()   

