from fastapi import APIRouter
from src.models.user import User
from src.application_logger import ApplicationLogger
from src.controllers.user_controller import UserController

logger = ApplicationLogger().get_logger("UserRoutes")
user_routes = APIRouter(prefix="/users", tags=["users"])
controller = UserController()

@user_routes.post("/register")
def register_user(user: User):
    logger.info("Routes - Register User Endpoint")
    return controller.register_user(user)

@user_routes.get("")
def get_all_users():
    logger.info("Routes - Get All Users Endpoint")
    return controller.get_all_users()   

@user_routes.get("/{id}")
def get_user_by_id(id: int):
    logger.info("Routes - Get User By ID Endpoint")
    return controller.get_user_by_id(id)

@user_routes.put("/{id}")
def update_user(id: int, new_user: User):
    logger.info("Routes - Update User By ID Endpoint")
    return controller.update_user(id, new_user)

@user_routes.delete("/{id}")
def delete_user(id: int):
    logger.info("Routes - Delete User By ID Endpoint")
    return controller.delete_user(id)