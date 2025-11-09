import os
from pathlib import Path
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", 5432))
DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
OAUTH_PORT = int(os.getenv("OAUTH_PORT", 8080))

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

TOKEN_FILE = Path("token.json")
CREDENTIALS_FILE = Path("credentials.json")
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]