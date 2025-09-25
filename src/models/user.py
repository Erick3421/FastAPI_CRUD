from typing import Optional
from pydantic import BaseModel, Field

class User(BaseModel):
    id: int
    name: str
    email: str
    senha: str