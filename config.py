import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", interpolate=False)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "price_intel")
MYSQL_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
    "port": int(os.getenv("MYSQL_PORT", "3306")),
    "user": os.getenv("MYSQL_USER", "price_intel_app"),
    "password": os.getenv("MYSQL_PASSWORD", ""),
    "charset": "utf8mb4",
    "connect_timeout": 10,
}
OUTPUT_CSV = BASE_DIR / "data" / "output.csv"

PRODUCT_URLS = [
    "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
    "https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html",
    "https://books.toscrape.com/catalogue/soumission_998/index.html",
    "https://books.toscrape.com/catalogue/sharp-objects_997/index.html",
    "https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html",
]
