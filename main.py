import logging
from config import PRODUCT_URLS
from src.scraper import scrape_all
from src.storage import init_db, save_results, export_csv
from src.analyzer import detect_price_drops
from src.llm_summary import generate_summary

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")
logger = logging.getLogger(__name__)

def run():
    logger.info("=== Price Intel Run Started ===")

    init_db()

    logger.info(f"Scraping {len(PRODUCT_URLS)} products...")
    results = scrape_all(PRODUCT_URLS)

    logger.info("Detecting price drops...")
    alerts = detect_price_drops(results)

    logger.info("Saving to database...")
    save_results(results)

    logger.info("Exporting CSV...")
    df = export_csv()

    logger.info("Generating LLM summary...")
    summary = generate_summary(results, alerts)

    logger.info("=== Run Complete ===")

    print("\n📊 SAMPLE DATA:")
    print(df[["title", "price", "rating", "availability"]].head())

    if alerts:
        print("\n🔻 PRICE DROP ALERTS:")
        for a in alerts:
            print(f"  {a['title']}: £{a['old_price']} → £{a['new_price']} (↓{a['drop_pct']}%)")
    else:
        print("\nNo price drops this run.")

    if summary:
        print("\n🤖 AI SUMMARY:")
        print(summary)

if __name__ == "__main__":
    run()
