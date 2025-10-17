from pymongo.mongo_client import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()
mongo_link = os.getenv("DB_URI")
tenant = os.getenv("TENANT")

client = MongoClient(mongo_link)
try:
    # The ismaster command is cheap and does not require auth.
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)  

mongo_db = client[f"{tenant}-app-testing"]
collection = mongo_db[f"{tenant}-test-devices3"]