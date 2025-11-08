-- SQLite Database Schema for Real-Time Financial Dashboard
-- Created: November 7, 2025
-- Updated: November 8, 2025 - Added business_units table

-- Drop existing tables if they exist
DROP TABLE IF EXISTS alerts;
DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS business_units;

-- ==================== BUSINESS UNITS TABLE ====================
CREATE TABLE business_units (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    unit_id TEXT UNIQUE NOT NULL,  -- 'HQ' or 'JHB'
    name TEXT NOT NULL,  -- 'Head Office' or 'Johannesburg Branch'
    currency TEXT NOT NULL,  -- 'GBP' or 'ZAR'
    balance REAL DEFAULT 0.0,
    location_city TEXT,
    location_lat REAL,
    location_lng REAL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for business_units table
CREATE UNIQUE INDEX idx_business_units_unit_id ON business_units(unit_id);

-- ==================== TRANSACTIONS TABLE ====================
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    business_unit_id TEXT NOT NULL,  -- 'HQ' or 'JHB'
    business_name TEXT NOT NULL,
    transaction_type TEXT NOT NULL CHECK (transaction_type IN ('income', 'expense')),
    amount REAL NOT NULL,
    currency TEXT NOT NULL,  -- 'GBP' or 'ZAR'
    category TEXT NOT NULL,
    description TEXT,
    counterparty TEXT,  -- Supplier/Customer name
    timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    account_balance REAL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for transactions table
CREATE INDEX idx_transactions_business_unit_id ON transactions(business_unit_id);
CREATE INDEX idx_transactions_timestamp ON transactions(timestamp);
CREATE INDEX idx_transactions_type ON transactions(transaction_type);
CREATE INDEX idx_transactions_category ON transactions(category);
CREATE INDEX idx_transactions_business_timestamp ON transactions(business_unit_id, timestamp DESC);

-- ==================== ALERTS TABLE ====================
CREATE TABLE alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    business_unit_id TEXT NOT NULL,  -- 'HQ' or 'JHB'
    business_name TEXT NOT NULL,
    alert_type TEXT NOT NULL CHECK (alert_type IN ('anomaly', 'threshold_breach', 'cash_flow_dip', 'large_transaction', 'statistical_anomaly', 'category_anomaly')),
    severity TEXT NOT NULL CHECK (severity IN ('low', 'medium', 'high', 'critical')),
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    recommended_action TEXT,
    detected_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    is_read INTEGER NOT NULL DEFAULT 0,  -- SQLite uses 0/1 for boolean
    is_resolved INTEGER NOT NULL DEFAULT 0,
    resolved_at DATETIME,
    transaction_id INTEGER,
    amount REAL,
    metadata_json TEXT
);


-- Indexes for alerts table
CREATE INDEX idx_alerts_business_unit_id ON alerts(business_unit_id);
CREATE INDEX idx_alerts_detected_at ON alerts(detected_at);
CREATE INDEX idx_alerts_severity ON alerts(severity);
CREATE INDEX idx_alerts_is_read ON alerts(is_read);
CREATE INDEX idx_alerts_is_resolved ON alerts(is_resolved);
CREATE INDEX idx_alerts_business_unread ON alerts(business_unit_id, is_read) WHERE is_read = 0;
CREATE INDEX idx_alerts_business_unresolved ON alerts(business_unit_id, is_resolved) WHERE is_resolved = 0;

-- ==================== OPPORTUNITIES TABLE ====================
-- AI-detected business opportunities shown as "Tinder cards"
CREATE TABLE opportunities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    opportunity_type TEXT NOT NULL,  -- 'forex_hedging', 'payment_optimization', 'supplier_diversification', 'working_capital'
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    potential_value REAL,  -- Estimated value in ZAR
    priority TEXT NOT NULL CHECK (priority IN ('low', 'medium', 'high', 'critical')),
    
    -- AI-generated insights
    insight_summary TEXT NOT NULL,  -- Main insight for the card
    recommended_action TEXT NOT NULL,  -- What should they do
    data_points TEXT,  -- JSON array of supporting data points
    
    -- Status
    is_active INTEGER NOT NULL DEFAULT 1,  -- Show in swipe deck
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at DATETIME  -- Optional expiry for time-sensitive opportunities
);

-- Indexes for opportunities table
CREATE INDEX idx_opportunities_type ON opportunities(opportunity_type);
CREATE INDEX idx_opportunities_priority ON opportunities(priority);
CREATE INDEX idx_opportunities_active ON opportunities(is_active);
CREATE INDEX idx_opportunities_created ON opportunities(created_at DESC);

-- ==================== OPPORTUNITY SWIPES TABLE ====================
-- Track business unit interactions with opportunities
CREATE TABLE opportunity_swipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    opportunity_id INTEGER NOT NULL,
    business_unit_id TEXT NOT NULL,  -- 'HQ' or 'JHB'
    action TEXT NOT NULL CHECK (action IN ('interested', 'not_now', 'dismissed')),
    
    -- Track when and by whom
    swiped_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,  -- Optional notes from business
    
    FOREIGN KEY (opportunity_id) REFERENCES opportunities(id)
);

-- Indexes for opportunity_swipes table
CREATE INDEX idx_swipes_opportunity ON opportunity_swipes(opportunity_id);
CREATE INDEX idx_swipes_business_unit ON opportunity_swipes(business_unit_id);
CREATE INDEX idx_swipes_action ON opportunity_swipes(action);
CREATE INDEX idx_swipes_swiped_at ON opportunity_swipes(swiped_at DESC);
