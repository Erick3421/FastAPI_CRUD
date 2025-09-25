from src.models.user import User 
from src.application_logger import ApplicationLogger


logger = ApplicationLogger().get_logger("UserService")
class UserService:

    _list_users = []

    def __init__(self):
        logger.info("UserService initialized")

    def register_user(self, user: User):
        logger.info("UserService - Register User")
        self._list_users.append(user)
        return user
    
    def list_all_users(self):
        logger.info("UserService - List All User")
        return self._list_users
    
    def get_user_by_id(self, id: int):
        logger.info("UserService - Get User By ID")
        for user in self._list_users:
            if user.id == id:
                return user
        return None
    
    def delete_users(self, id: int):
        logger.info("UserService - Delete User By Id")
        for user in self._list_users:
            if user.id == id:
                self._list_users.remove(user)
                return True
        return False

    def update_user(self, id: int, new_user: User):
        logger.info("UserService - Update User By Id")
        for index, user in enumerate(self._list_users):
            if user.id == id:
                self._list_users[index] = new_user
                return new_user
        return None