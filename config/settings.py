from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv(
    "BASE_URL",
    "https://practicesoftwaretesting.com"
)

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://api.practicesoftwaretesting.com"
)

EMAIL = os.getenv(
    "EMAIL",
    "customer3@practicesoftwaretesting.com"
)

PASSWORD = os.getenv(
    "PASSWORD",
    "pass123"
)