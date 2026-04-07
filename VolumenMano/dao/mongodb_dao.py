import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv() # Carga variables del .env [cite: 9, 30]

class MongoDAO:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MongoDAO, cls).__new__(cls)
            try:
                uri = os.getenv("MONGODB_URI")
                db_name = os.getenv("DATABASE_NAME")
                cls._instance.client = MongoClient(uri, serverSelectionTimeoutMS=5000)
                cls._instance.db = cls._instance.client[db_name]
                # Test de conexión
                cls._instance.client.admin.command('ping')
                cls._instance.status = True
            except Exception:
                cls._instance.status = False
        return cls._instance

    def insert_session(self, session_data):
        if self.status:
            return self.db.sessions.insert_one(session_data)

    def insert_volume_event(self, event_data):
        if self.status:
            return self.db.volume_events.insert_one(event_data)