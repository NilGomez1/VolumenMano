import os
from dotenv import load_dotenv

# Cargar el archivo .env
load_dotenv()


class Settings:
    MONGODB_URI = os.getenv("MONGODB_URI")
    DATABASE_NAME = os.getenv("DATABASE_NAME", "hand_tracking_db")

    # Configuraciones de la cámara y gestos
    MIN_DETECTION_CONFIDENCE = 0.7
    MIN_TRACKING_CONFIDENCE = 0.7