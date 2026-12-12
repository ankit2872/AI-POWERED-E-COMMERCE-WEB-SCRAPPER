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
