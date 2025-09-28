from fastapi import FastAPI
from src.application_logger import ApplicationLogger
from  src.routes.user_routes import user_routes

app = FastAPI()
logger = ApplicationLogger().get_logger("MAIN")
app.include_router(user_routes)