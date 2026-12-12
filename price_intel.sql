-- Price Intel | MySQL 8.0.19 or later
-- Run this script once in MySQL Workbench or the mysql client.
-- All 40 original observations are imported only if price_history is empty.
SET NAMES utf8mb4;
CREATE DATABASE IF NOT EXISTS price_intel CHARACTER SET utf8mb4;
USE price_intel;

CREATE TABLE IF NOT EXISTS price_history (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    url TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL,
    title TEXT,
    price DECIMAL(12, 2),
    rating DOUBLE,
    availability TEXT,
    scraped_at DATETIME(6) NOT NULL,
    PRIMARY KEY (id),
    INDEX idx_product_time (url(191), scraped_at, id)
) ENGINE=InnoDB DEFAULT CHARACTER SET utf8mb4;

-- Original price history. Insert the entire snapshot only into an empty table.
INSERT INTO price_history (id, url, title, price, rating, availability, scraped_at)
SELECT snapshot.*
FROM (VALUES
    ROW(1, 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'A Light in the Attic', 51.77, 3.0, 'In stock (22 available)', '2026-04-09 13:46:52.314518'),
    ROW(2, 'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html', 'Tipping the Velvet', 53.74, 1.0, 'In stock (20 available)', '2026-04-09 13:46:52.314518'),
    ROW(3, 'https://books.toscrape.com/catalogue/soumission_998/index.html', 'Soumission', 50.10, 1.0, 'In stock (20 available)', '2026-04-09 13:46:52.314518'),
    ROW(4, 'https://books.toscrape.com/catalogue/sharp-objects_997/index.html', 'Sharp Objects', 47.82, 4.0, 'In stock (20 available)', '2026-04-09 13:46:52.314518'),
    ROW(5, 'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html', 'Sapiens: A Brief History of Humankind', 54.23, 5.0, 'In stock (20 available)', '2026-04-09 13:46:52.314518'),
    ROW(6, 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'A Light in the Attic', 51.77, 3.0, 'In stock (22 available)', '2026-04-09 13:50:00.525677'),
    ROW(7, 'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html', 'Tipping the Velvet', 53.74, 1.0, 'In stock (20 available)', '2026-04-09 13:50:00.525677'),
    ROW(8, 'https://books.toscrape.com/catalogue/soumission_998/index.html', 'Soumission', 50.10, 1.0, 'In stock (20 available)', '2026-04-09 13:50:00.525677'),
    ROW(9, 'https://books.toscrape.com/catalogue/sharp-objects_997/index.html', 'Sharp Objects', 47.82, 4.0, 'In stock (20 available)', '2026-04-09 13:50:00.525677'),
    ROW(10, 'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html', 'Sapiens: A Brief History of Humankind', 54.23, 5.0, 'In stock (20 available)', '2026-04-09 13:50:00.525677'),
    ROW(11, 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'A Light in the Attic', 51.77, 3.0, 'In stock (22 available)', '2026-04-09 13:54:42.665033'),
    ROW(12, 'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html', 'Tipping the Velvet', 53.74, 1.0, 'In stock (20 available)', '2026-04-09 13:54:42.665033'),
    ROW(13, 'https://books.toscrape.com/catalogue/soumission_998/index.html', 'Soumission', 50.10, 1.0, 'In stock (20 available)', '2026-04-09 13:54:42.665033'),
    ROW(14, 'https://books.toscrape.com/catalogue/sharp-objects_997/index.html', 'Sharp Objects', 47.82, 4.0, 'In stock (20 available)', '2026-04-09 13:54:42.665033'),
    ROW(15, 'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html', 'Sapiens: A Brief History of Humankind', 54.23, 5.0, 'In stock (20 available)', '2026-04-09 13:54:42.665033'),
    ROW(16, 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'A Light in the Attic', 51.77, 3.0, 'In stock (22 available)', '2026-04-09 13:56:48.847779'),
    ROW(17, 'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html', 'Tipping the Velvet', 53.74, 1.0, 'In stock (20 available)', '2026-04-09 13:56:48.847779'),
    ROW(18, 'https://books.toscrape.com/catalogue/soumission_998/index.html', 'Soumission', 50.10, 1.0, 'In stock (20 available)', '2026-04-09 13:56:48.847779'),
    ROW(19, 'https://books.toscrape.com/catalogue/sharp-objects_997/index.html', 'Sharp Objects', 47.82, 4.0, 'In stock (20 available)', '2026-04-09 13:56:48.847779'),
    ROW(20, 'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html', 'Sapiens: A Brief History of Humankind', 54.23, 5.0, 'In stock (20 available)', '2026-04-09 13:56:48.847779'),
    ROW(21, 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'A Light in the Attic', 51.77, 3.0, 'In stock (22 available)', '2026-04-09 14:01:37.167044'),
    ROW(22, 'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html', 'Tipping the Velvet', 53.74, 1.0, 'In stock (20 available)', '2026-04-09 14:01:37.167044'),
    ROW(23, 'https://books.toscrape.com/catalogue/soumission_998/index.html', 'Soumission', 50.10, 1.0, 'In stock (20 available)', '2026-04-09 14:01:37.167044'),
    ROW(24, 'https://books.toscrape.com/catalogue/sharp-objects_997/index.html', 'Sharp Objects', 47.82, 4.0, 'In stock (20 available)', '2026-04-09 14:01:37.167044'),
    ROW(25, 'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html', 'Sapiens: A Brief History of Humankind', 54.23, 5.0, 'In stock (20 available)', '2026-04-09 14:01:37.167044'),
    ROW(26, 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'A Light in the Attic', 51.77, 3.0, 'In stock (22 available)', '2026-04-09 14:04:40.062268'),
    ROW(27, 'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html', 'Tipping the Velvet', 53.74, 1.0, 'In stock (20 available)', '2026-04-09 14:04:40.062268'),
    ROW(28, 'https://books.toscrape.com/catalogue/soumission_998/index.html', 'Soumission', 50.10, 1.0, 'In stock (20 available)', '2026-04-09 14:04:40.062268'),
    ROW(29, 'https://books.toscrape.com/catalogue/sharp-objects_997/index.html', 'Sharp Objects', 47.82, 4.0, 'In stock (20 available)', '2026-04-09 14:04:40.062268'),
    ROW(30, 'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html', 'Sapiens: A Brief History of Humankind', 54.23, 5.0, 'In stock (20 available)', '2026-04-09 14:04:40.062268'),
    ROW(31, 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'A Light in the Attic', 51.77, 3.0, 'In stock (22 available)', '2026-04-09 14:06:15.769095'),
    ROW(32, 'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html', 'Tipping the Velvet', 53.74, 1.0, 'In stock (20 available)', '2026-04-09 14:06:15.769095'),
    ROW(33, 'https://books.toscrape.com/catalogue/soumission_998/index.html', 'Soumission', 50.10, 1.0, 'In stock (20 available)', '2026-04-09 14:06:15.769095'),
    ROW(34, 'https://books.toscrape.com/catalogue/sharp-objects_997/index.html', 'Sharp Objects', 47.82, 4.0, 'In stock (20 available)', '2026-04-09 14:06:15.769095'),
    ROW(35, 'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html', 'Sapiens: A Brief History of Humankind', 54.23, 5.0, 'In stock (20 available)', '2026-04-09 14:06:15.769095'),
    ROW(36, 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'A Light in the Attic', 51.77, 3.0, 'In stock (22 available)', '2026-04-09 14:08:45.331006'),
    ROW(37, 'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html', 'Tipping the Velvet', 53.74, 1.0, 'In stock (20 available)', '2026-04-09 14:08:45.331006'),
    ROW(38, 'https://books.toscrape.com/catalogue/soumission_998/index.html', 'Soumission', 50.10, 1.0, 'In stock (20 available)', '2026-04-09 14:08:45.331006'),
    ROW(39, 'https://books.toscrape.com/catalogue/sharp-objects_997/index.html', 'Sharp Objects', 47.82, 4.0, 'In stock (20 available)', '2026-04-09 14:08:45.331006'),
    ROW(40, 'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html', 'Sapiens: A Brief History of Humankind', 54.23, 5.0, 'In stock (20 available)', '2026-04-09 14:08:45.331006')
) AS snapshot
WHERE NOT EXISTS (SELECT 1 FROM price_history);

COMMIT;
SELECT COUNT(*) AS observations, COUNT(DISTINCT url) AS products FROM price_history;
