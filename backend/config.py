import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
}
EMAIL_SETTINGS = {
    "host": os.getenv("EMAIL_HOST"),
    "port": int(os.getenv("EMAIL_PORT")),
    "user": os.getenv("EMAIL_USER"),
    "password": os.getenv("EMAIL_PASS"),
    "alert_recipient": os.getenv("ALERT_EMAIL"),
}