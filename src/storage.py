"""MySQL persistence for the price scraper."""

import logging
import re
from datetime import datetime

import pandas as pd
import pymysql
from pymysql.constants import ER

from config import BASE_DIR, MYSQL_CONFIG, MYSQL_DATABASE, OUTPUT_CSV

logger = logging.getLogger(__name__)
SQL_DIR = BASE_DIR / "database"


def _connect():
    return pymysql.connect(database=MYSQL_DATABASE, **MYSQL_CONFIG)


def init_db():
    """Set up a new database and restore the original history on first use."""
    if not re.fullmatch(r"[A-Za-z0-9_]{1,64}", MYSQL_DATABASE):
        raise ValueError("MYSQL_DATABASE must have 1–64 letters, digits or underscores.")

    with pymysql.connect(**MYSQL_CONFIG) as conn, conn.cursor() as cursor:
        try:
            conn.select_db(MYSQL_DATABASE)
        except pymysql.MySQLError as exc:
            if exc.args[0] != ER.BAD_DB_ERROR:
                raise
            # Identifiers cannot be bound as parameters. The name is validated above.
            cursor.execute(
                f"CREATE DATABASE IF NOT EXISTS `{MYSQL_DATABASE}` CHARACTER SET utf8mb4"
            )
            conn.select_db(MYSQL_DATABASE)

        try:
            cursor.execute("SELECT id FROM price_history LIMIT 1")
            empty = cursor.fetchone() is None
        except pymysql.MySQLError as exc:
            if exc.args[0] != ER.NO_SUCH_TABLE:
                raise
            cursor.execute((SQL_DIR / "schema.sql").read_text(encoding="utf-8"))
            empty = True

        if empty:
            cursor.execute((SQL_DIR / "history.sql").read_text(encoding="utf-8"))
            imported = cursor.rowcount
            conn.commit()
            logger.info("Imported %d historical observations.", imported)
    logger.info("MySQL database %s is ready.", MYSQL_DATABASE)


def save_results(results):
    """Save a scrape as one transaction, with a common observation time."""
    scraped_at = datetime.now()
    rows = [
        (r["url"], r["title"], r["price"], r["rating"], r["availability"], scraped_at)
        for r in results
    ]
    if not rows:
        return
    with _connect() as conn, conn.cursor() as cursor:
        cursor.executemany(
            """
            INSERT INTO price_history (url, title, price, rating, availability, scraped_at)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            rows,
        )
        conn.commit()
    logger.info("Saved %d records to MySQL.", len(rows))


def get_previous_price(url):
    # The analyzer runs before save_results, so the latest valid row is the baseline.
    with _connect() as conn, conn.cursor() as cursor:
        cursor.execute(
            """
            SELECT price FROM price_history
            WHERE url = %s AND price IS NOT NULL
            ORDER BY scraped_at DESC, id DESC
            LIMIT 1
            """,
            (url,),
        )
        row = cursor.fetchone()
    # The scraper and analyzer use floats, while MySQL returns DECIMAL values.
    return float(row[0]) if row else None


def export_csv():
    with _connect() as conn, conn.cursor() as cursor:
        cursor.execute(
            """
            SELECT id, url, title, price, rating, availability, scraped_at
            FROM price_history ORDER BY scraped_at DESC, id ASC
            """
        )
        columns = [column[0] for column in cursor.description]
        df = pd.DataFrame.from_records(cursor.fetchall(), columns=columns, coerce_float=True)
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_CSV, index=False, date_format="%Y-%m-%dT%H:%M:%S.%f")
    logger.info("Exported %d rows to %s.", len(df), OUTPUT_CSV)
    return df


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    init_db()
    export_csv()
