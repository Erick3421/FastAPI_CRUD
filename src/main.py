from typing import Union
from fastapi import FastAPI
from src.application_logger import ApplicationLogger
from src.controllers.user_controller import UserController

app = FastAPI()
logger = ApplicationLogger().get_logger("main")
user = UserController()

@app.get("/")
def main():
    logger.info("main - initialized")
    return {"message": user.getAllUsers()}    