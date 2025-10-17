from fastapi import FastAPI
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from routers.route import router

app = FastAPI()

app.include_router(router, prefix="/v1/devices", tags=["Devices"])

