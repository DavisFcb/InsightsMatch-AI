import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # PostgreSQL configuration for financial dashboard
    DB_SERVER = os.getenv("DB_SERVER", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "financial_dashboard")
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")
    DEBUG = os.getenv("DEBUG", "True")
    
    # Analytics configuration
    ANOMALY_THRESHOLD = float(os.getenv("ANOMALY_THRESHOLD", "2.5"))  # Standard deviations
    LARGE_TRANSACTION_THRESHOLD = float(os.getenv("LARGE_TRANSACTION_THRESHOLD", "10000"))
    CASH_FLOW_DIP_THRESHOLD = float(os.getenv("CASH_FLOW_DIP_THRESHOLD", "0.3"))  # 30% drop
    
    # Streaming configuration
    TRANSACTION_INTERVAL = int(os.getenv("TRANSACTION_INTERVAL", "5"))  # seconds
    
    @property
    def DATABASE_URL(self) -> str:
        # Support both PostgreSQL and SQLite for development
        # Default to SQLite for easier setup
        if os.getenv("USE_SQLITE", "True").lower() == "true":
            print('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa')
            sqlite_path = os.getenv("SQLITE_DB_PATH", "./database/financial_dashboard.db")
            return f"sqlite:///{sqlite_path}"
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_SERVER}:{self.DB_PORT}/{self.DB_NAME}"

settings = Settings()
