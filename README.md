# AI-POWERED-E-COMMERCE-WEB-SCRAPPER

## Price Intel with MySQL

The scraper stores product prices in MySQL, checks for price drops, exports a CSV and optionally generates an OpenRouter summary. The package contains all 40 observations from the original SQLite database, covering five books and eight scrapes. You can set up the database without opening a browser.

## 1. Prepare MySQL

Start MySQL Server 8.4. You can use an existing account with CREATE, SELECT and INSERT permissions on the new database. To create a dedicated local account, replace the sample password and run the following in MySQL Workbench as an administrator.

```sql
CREATE DATABASE IF NOT EXISTS price_intel CHARACTER SET utf8mb4;
CREATE USER 'price_intel_app'@'127.0.0.1' IDENTIFIED BY 'replace-with-your-own-password';
GRANT CREATE, SELECT, INSERT ON price_intel.* TO 'price_intel_app'@'127.0.0.1';
```

If you use an existing account, skip the CREATE USER statement and grant permissions to that account if needed. The application can create the database itself if the account has permission. Once the table exists, normal runs only need SELECT and INSERT.

## 2. Install dependencies

Use Python 3.11 or 3.12. Clone the project or open a terminal in the downloaded folder that contains `main.py`.

```bash
git clone https://github.com/ankit2872/AI-POWERED-E-COMMERCE-WEB-SCRAPPER.git
cd AI-POWERED-E-COMMERCE-WEB-SCRAPPER
```

**macOS or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `MYSQL_USER` and `MYSQL_PASSWORD` to your own account details. The defaults connect to `127.0.0.1` on port `3306` and use the database `price_intel`. Keep the file private. Leave `OPENROUTER_API_KEY` blank to skip AI summaries or copy that value from your original local configuration.

## 3. Initialize and check the database

```bash
python -m src.storage
```

This creates the table using `database/schema.sql` and imports `database/history.sql` if the table is empty. It then writes the full history to `data/output.csv`. A clean setup should export **40 rows**. Repeating the command leaves existing records unchanged. If you empty the entire table, the next initialization restores the 40 original rows.

For a manual import, open the bundled `price_intel.sql` in MySQL Workbench and execute the whole script. It uses the default database name. The Python setup and Workbench import are alternatives. If you use another database name, set `MYSQL_DATABASE` in `.env` and use the Python setup.

Check the result in Workbench.

```sql
SELECT COUNT(*) AS observations, COUNT(DISTINCT url) AS products
FROM price_intel.price_history;

SELECT id, title, price, rating, availability, scraped_at
FROM price_intel.price_history
ORDER BY scraped_at DESC, id DESC
LIMIT 5;
```

## 4. Run the scraper

Install Google Chrome and run the following command.

```bash
python main.py
```

Selenium locates Chrome automatically. The five demo URLs in `config.py` point to [Books to Scrape](https://books.toscrape.com/). Each run checks the most recent nonempty price for each URL, saves the new batch in one transaction and rewrites the CSV. Prices use two decimal places. The original IDs and local timestamps, including microseconds, are preserved.

If MySQL reports access denied, check the username, password, account host and grants. For a connection refused error, check that MySQL Server is running on the host and port in `.env`.

## Optional database tests

The tests create and remove temporary databases named `price_intel_test_*`. Use a local test account with those permissions. They do not scrape websites or call OpenRouter.

```bash
RUN_MYSQL_TESTS=1 python -m unittest discover -s tests -v
```

In PowerShell, set `$env:RUN_MYSQL_TESTS = "1"` first, then run `python -m unittest discover -s tests -v`.

Original project by [Anshul Chandra](https://github.com/anshulapi).
