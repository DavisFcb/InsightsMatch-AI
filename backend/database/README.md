# Database Schema Setup Guide

This directory contains SQL schema files for the Real-Time Financial Dashboard.

## Files

- `schema_postgresql.sql` - PostgreSQL database schema
- `schema_sqlite.sql` - SQLite database schema (for development/testing)

## Quick Start

### Option 1: SQLite (Development)

```bash
# Create database from schema
cd backend/database
sqlite3 financial_dashboard.db < schema_sqlite.sql

# Verify tables
sqlite3 financial_dashboard.db ".tables"
sqlite3 financial_dashboard.db ".schema transactions"
```

### Option 2: PostgreSQL (Production)

```bash
# Create database
createdb financial_dashboard

# Run schema
psql -d financial_dashboard -f schema_postgresql.sql

# Verify tables
psql -d financial_dashboard -c "\dt"
psql -d financial_dashboard -c "\d transactions"
```

## Schema Overview

### Tables

#### `transactions`
Stores all financial transactions for businesses.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER/SERIAL | Primary key (auto-increment) |
| business_id | VARCHAR(50) | Business identifier |
| business_name | VARCHAR(255) | Business display name |
| transaction_type | VARCHAR(20) | 'income' or 'expense' |
| amount | DECIMAL(15,2) | Transaction amount |
| category | VARCHAR(100) | Transaction category |
| description | TEXT | Transaction description |
| timestamp | DATETIME | Transaction timestamp |
| account_balance | DECIMAL(15,2) | Balance after transaction |
| merchant | VARCHAR(255) | Merchant/source name |
| created_at | DATETIME | Record creation timestamp |

**Indexes:**
- business_id
- timestamp
- transaction_type
- category
- composite (business_id, timestamp DESC)

#### `alerts`
Stores anomaly detection alerts and notifications.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER/SERIAL | Primary key (auto-increment) |
| business_id | VARCHAR(50) | Business identifier |
| business_name | VARCHAR(255) | Business display name |
| alert_type | VARCHAR(50) | Alert category |
| severity | VARCHAR(20) | 'low', 'medium', 'high', 'critical' |
| title | VARCHAR(255) | Alert title |
| description | TEXT | Alert details |
| recommended_action | TEXT | Suggested resolution |
| detected_at | DATETIME | Alert detection time |
| is_read | BOOLEAN | Read status |
| is_resolved | BOOLEAN | Resolution status |
| resolved_at | DATETIME | Resolution timestamp |
| transaction_id | INTEGER | Related transaction ID |
| amount | DECIMAL(15,2) | Related amount |
| metadata_json | TEXT | Additional JSON metadata |

**Indexes:**
- business_id
- detected_at
- severity
- is_read
- is_resolved
- composite (business_id, is_read) WHERE is_read = FALSE
- composite (business_id, is_resolved) WHERE is_resolved = FALSE

## Configuration

Update your `.env` file with database connection details:

### For SQLite:
```env
USE_SQLITE=true
SQLITE_DB_PATH=./database/financial_dashboard.db
```

### For PostgreSQL:
```env
USE_SQLITE=false
DATABASE_URL=postgresql://user:password@localhost:5432/financial_dashboard
```

## Using with FastAPI

The application will automatically create tables using SQLAlchemy if they don't exist:

```python
# In app/core/database.py
Base.metadata.create_all(bind=engine)
```

However, using these SQL files gives you more control over:
- Explicit indexes
- Check constraints
- Comments/documentation
- Sample data insertion

## Migration Strategy

1. **Development**: Use SQLite with `schema_sqlite.sql`
2. **Testing**: Use PostgreSQL with `schema_postgresql.sql`
3. **Production**: Use PostgreSQL with proper backups

## Sample Data

Both schema files include commented sample data. Uncomment the INSERT statements to populate initial data:

```sql
-- In schema_postgresql.sql or schema_sqlite.sql
-- Remove the -- before INSERT statements
INSERT INTO transactions (business_id, business_name, ...)
VALUES (...);
```

## Maintenance

### Backup (PostgreSQL)
```bash
pg_dump financial_dashboard > backup_$(date +%Y%m%d).sql
```

### Backup (SQLite)
```bash
sqlite3 financial_dashboard.db ".backup backup_$(date +%Y%m%d).db"
```

### Clear Data
```sql
-- PostgreSQL
TRUNCATE TABLE alerts, transactions RESTART IDENTITY CASCADE;

-- SQLite
DELETE FROM alerts;
DELETE FROM transactions;
DELETE FROM sqlite_sequence WHERE name IN ('alerts', 'transactions');
```

## Performance Tips

1. **Regular ANALYZE** (PostgreSQL):
   ```sql
   ANALYZE transactions;
   ANALYZE alerts;
   ```

2. **VACUUM** (SQLite):
   ```bash
   sqlite3 financial_dashboard.db "VACUUM;"
   ```

3. **Monitor Index Usage**:
   ```sql
   -- PostgreSQL
   SELECT schemaname, tablename, indexname, idx_scan
   FROM pg_stat_user_indexes
   ORDER BY idx_scan;
   ```

## Troubleshooting

### Connection Issues
- Verify database exists: `psql -l` or check SQLite file
- Check credentials in `.env`
- Ensure database service is running

### Schema Mismatch
- Drop and recreate tables
- Or use SQLAlchemy migrations (Alembic)

### Permission Errors
```sql
-- PostgreSQL: Grant permissions
GRANT ALL PRIVILEGES ON DATABASE financial_dashboard TO your_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO your_user;
```
