from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")
logger = logging.getLogger(__name__)

def create_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
    driver = webdriver.Chrome(options=options)
    return driver

def scrape_product(driver, url):
    try:
        logger.info(f"Scraping: {url}")
        driver.get(url)

        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "article"))
        )

        soup = BeautifulSoup(driver.page_source, "lxml")

        # Title
        title = soup.select_one("h1")
        title = title.get_text(strip=True) if title else "N/A"

        # Price
        price = soup.select_one("p.price_color")
        if price:
            raw = price.get_text(strip=True).replace("Â", "").replace("£", "").replace("£", "").strip()
            try:
                price = float(raw)
            except ValueError:
                price = None
        else:
            price = None

        # Rating (word to number)
        rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
        rating_el = soup.select_one("p.star-rating")
        rating = None
        if rating_el:
            word = rating_el.get("class", [None])[-1]
            rating = rating_map.get(word)

        # Availability
        avail = soup.select_one("p.availability")
        availability = avail.get_text(strip=True) if avail else "Unknown"

        result = {
            "url": url,
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability,
        }

        logger.info(f"Got: {title} | £{price} | Rating: {rating}/5 | {availability}")
        return result

    except Exception as e:
        logger.error(f"Failed: {url} — {e}")
        return {
            "url": url,
            "title": "ERROR",
            "price": None,
            "rating": None,
            "availability": "Unknown",
        }

def scrape_all(urls):
    driver = create_driver()
    results = []
    try:
        for url in urls:
            data = scrape_product(driver, url)
            results.append(data)
            time.sleep(1)
    finally:
        driver.quit()
    return results
