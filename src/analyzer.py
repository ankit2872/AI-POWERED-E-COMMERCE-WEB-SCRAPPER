import logging
from src.storage import get_previous_price

logger = logging.getLogger(__name__)

def detect_price_drops(results):
    alerts = []

    for r in results:
        if r["price"] is None:
            continue

        prev_price = get_previous_price(r["url"])

        if prev_price is None:
            logger.info(f"First run for: {r['title']} — no previous price to compare.")
            continue

        if r["price"] < prev_price:
            drop = round(prev_price - r["price"], 2)
            pct = round((drop / prev_price) * 100, 1)
            alert = {
                "title": r["title"],
                "url": r["url"],
                "old_price": prev_price,
                "new_price": r["price"],
                "drop": drop,
                "drop_pct": pct,
            }
            alerts.append(alert)
            logger.info(f"PRICE DROP: {r['title']} dropped £{drop} ({pct}%)")

        elif r["price"] > prev_price:
            rise = round(r["price"] - prev_price, 2)
            logger.info(f"Price RISE: {r['title']} went up £{rise}")

        else:
            logger.info(f"No change: {r['title']} still £{r['price']}")

    return alerts
