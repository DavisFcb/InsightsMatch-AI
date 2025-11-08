-- PostgreSQL Database Schema for Real-Time Financial Dashboard
-- Created: November 7, 2025

-- Drop existing tables if they exist
DROP TABLE IF EXISTS alerts CASCADE;
DROP TABLE IF EXISTS transactions CASCADE;

-- ==================== TRANSACTIONS TABLE ====================
CREATE TABLE transactions (
    id SERIAL PRIMARY KEY,
    business_id VARCHAR(50) NOT NULL,
    business_name VARCHAR(255) NOT NULL,
    transaction_type VARCHAR(20) NOT NULL CHECK (transaction_type IN ('income', 'expense')),
    amount DECIMAL(15, 2) NOT NULL,
    category VARCHAR(100) NOT NULL,
    description TEXT,
    timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    account_balance DECIMAL(15, 2),
    merchant VARCHAR(255),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for transactions table
CREATE INDEX idx_transactions_business_id ON transactions(business_id);
CREATE INDEX idx_transactions_timestamp ON transactions(timestamp);
CREATE INDEX idx_transactions_type ON transactions(transaction_type);
CREATE INDEX idx_transactions_category ON transactions(category);
CREATE INDEX idx_transactions_business_timestamp ON transactions(business_id, timestamp DESC);

-- ==================== ALERTS TABLE ====================
CREATE TABLE alerts (
    id SERIAL PRIMARY KEY,
    business_id VARCHAR(50) NOT NULL,
    business_name VARCHAR(255) NOT NULL,
    alert_type VARCHAR(50) NOT NULL CHECK (alert_type IN ('anomaly', 'threshold_breach', 'cash_flow_dip', 'large_transaction', 'statistical_anomaly', 'category_anomaly')),
    severity VARCHAR(20) NOT NULL CHECK (severity IN ('low', 'medium', 'high', 'critical')),
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    recommended_action TEXT,
    detected_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    is_read BOOLEAN NOT NULL DEFAULT FALSE,
    is_resolved BOOLEAN NOT NULL DEFAULT FALSE,
    resolved_at TIMESTAMP NULL,
    transaction_id INTEGER NULL,
    amount DECIMAL(15, 2) NULL,
    metadata_json TEXT NULL
);

-- Indexes for alerts table
CREATE INDEX idx_alerts_business_id ON alerts(business_id);
CREATE INDEX idx_alerts_detected_at ON alerts(detected_at);
CREATE INDEX idx_alerts_severity ON alerts(severity);
CREATE INDEX idx_alerts_is_read ON alerts(is_read);
CREATE INDEX idx_alerts_is_resolved ON alerts(is_resolved);
CREATE INDEX idx_alerts_business_unread ON alerts(business_id, is_read) WHERE is_read = FALSE;
CREATE INDEX idx_alerts_business_unresolved ON alerts(business_id, is_resolved) WHERE is_resolved = FALSE;
