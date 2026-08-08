from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://practicesoftwaretesting.com")
EMAIL = os.getenv("EMAIL", "customer@practicesoftwaretesting.com")
PASSWORD = os.getenv("PASSWORD", "welcome01")