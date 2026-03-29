import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    APP_NAME = "RaceCraft"
    VERSION = "1.0.0"
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    
    # Data paths
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = os.path.join(BASE_DIR, "app", "data")
    RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
    PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")
    
    # Create directories if they don't exist
    os.makedirs(RAW_DATA_DIR, exist_ok=True)
    os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
    
    # Recovery Agent weights
    RECOVERY_WEIGHTS = {
        "net_gain": 0.5,
        "mid_race_recovery": 0.3,
        "consistency": 0.2
    }

config = Config()
