-- Create affiliate_analytics table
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

-- Create trending_keywords table
CREATE TABLE trending_keywords (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    keyword VARCHAR(100) NOT NULL,
    source VARCHAR(50),
    search_volume INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Grant permissions to anon role for basic read access
GRANT SELECT ON affiliate_analytics TO anon;
GRANT SELECT ON trending_keywords TO anon;

-- Grant full permissions to authenticated role
GRANT ALL PRIVILEGES ON affiliate_analytics TO authenticated;
GRANT ALL PRIVILEGES ON trending_keywords TO authenticated;

-- Grant sequence permissions for authenticated role
GRANT USAGE, SELECT ON SEQUENCE affiliate_analytics_id_seq TO authenticated;
GRANT USAGE, SELECT ON SEQUENCE trending_keywords_id_seq TO authenticated;