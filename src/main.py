from fastapi import FastAPI
from routes import base, data
from motor.motor_asyncio import AsyncIOMotorClient
from helpers.config import get_settings

app = FastAPI()
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Connect to MongoDB
    settings = get_settings()
    app.mongodb_client = AsyncIOMotorClient(settings.MONGODB_URL)
    app.mongodb = app.mongodb_client[settings.MONGODB_DATABASE]

    yield

    # Shutdown: Close MongoDB connection
    app.mongodb_client.close()

app.include_router(base.base_router)
app.include_router(data.data_router)