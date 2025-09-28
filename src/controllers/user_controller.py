from fastapi import APIRouter
from src.application_logger import ApplicationLogger
from src.models.user import User
from src.services.user_service import UserService

logger = ApplicationLogger().get_logger("UserController")
class UserController:
    
    _service: UserService

    def __init__(self):
        logger.info("UserController initialized")
        self._service = UserService()

    def register_user(self, user: User):
        logger.info("UserController - Register User")
        return self._service.register_user(user)

    def get_all_users(self):
        logger.info("UserController - Get All Users")
        return self._service.list_all_users()
    
    def get_user_by_id(self, id: int):
        logger.info("UserController - Get User By ID")
        return self._service.get_user_by_id(id)
    
    def delete_user(self, id: int):
        logger.info("UserController - Delete User By ID")
        return self._service.delete_users(id)
    
    def update_user(self, id: int, new_user: User):
        logger.info("UserController - Update User By ID")
        return self._service.update_user(id, new_user)