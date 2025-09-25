from fastapi import APIRouter
from src.application_logger import ApplicationLogger
from src.models.user import User

logger = ApplicationLogger().get_logger("UserController")

router = APIRouter()
user = User(id=1, name="John Doe", email="email@homtmila.com", senha="password123")
class UserController:
    
    def __init__(self):
        logger.info("UserController initialized")

    def getAllUsers(self):
        logger.info("UserController - Get All Users")
        return {"usuario": user}