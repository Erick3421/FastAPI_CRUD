from fastapi import APIRouter
from src.application_logger import ApplicationLogger
from src.models.user import User
from src.services.user_service import UserService

logger = ApplicationLogger().get_logger("UserController")

router = APIRouter(prefix="/users", tags=["Users"])

class UserController:
    
    _service: UserService

    def __init__(self):
        logger.info("UserController initialized")
        self._service = UserService()

    @router.post("/", response_model=User)
    def register_user(self, user: User):
        logger.info("UserController - Register User")
        return self._service.register_user(user)

    @router.get("/", response_model=list[User])
    def get_all_users(self):
        logger.info("UserController - Get All Users")
        return self._service.list_all_users()
    
    @router.get("/{id}", response_model=User)
    def get_user_by_id(self, id: int):
        logger.info("UserController - Get User By ID")
        return self._service.get_user_by_id(id)
    
    @router.delete("/{id}", response_model=bool)
    def delete_user(self, id: int):
        logger.info("UserController - Delete User By ID")
        return self._service.delete_users(id)
    
    @router.put("/{id}", response_model=User)
    def update_user(self, id: int, new_user: User):
        logger.info("UserController - Update User By ID")
        return self._service.update_user(id, new_user)