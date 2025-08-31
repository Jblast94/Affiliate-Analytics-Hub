CREATE TABLE affiliate_analytics (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    affiliate_network VARCHAR(50) NOT NULL,
    link_id VARCHAR(100) NOT NULL,
    niche VARCHAR(50),
    white_label_site VARCHAR(100),
    clicks INTEGER DEFAULT 0,
    conversions INTEGER DEFAULT 0,
    revenue DECIMAL(10, 2) DEFAULT 0.00,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE trending_keywords (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    keyword VARCHAR(100) NOT NULL,
    source VARCHAR(50),
    search_volume INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);)}}}