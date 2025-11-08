"""
Update transaction timestamps to recent dates for dashboard visualization.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from datetime import datetime, timedelta
from app.core.database import engine
from sqlalchemy import text

def update_transaction_dates():
    """Update all transactions to have dates within the last 30 days."""
    
    with engine.connect() as conn:
        # Get all transactions
        result = conn.execute(text("SELECT COUNT(*) FROM transactions"))
        total = result.scalar()
        print(f"Found {total} transactions to update")
        
        # Get HQ transactions (account='HO')
        result = conn.execute(text("SELECT id FROM transactions WHERE account='HO' ORDER BY id"))
        hq_ids = [row[0] for row in result.fetchall()]
        
        # Get JHB transactions (account='JHB01')
        result = conn.execute(text("SELECT id FROM transactions WHERE account='JHB01' ORDER BY id"))
        jhb_ids = [row[0] for row in result.fetchall()]
        
        print(f"HQ: {len(hq_ids)} transactions, JHB: {len(jhb_ids)} transactions")
        
        # Spread transactions over last 30 days
        now = datetime.utcnow()
        
        # Update HQ transactions (spread over 30 days, 1-2 per day)
        for i, txn_id in enumerate(hq_ids):
            days_ago = 30 - (i % 30)
            hours_offset = (i % 3) * 8  # Spread throughout the day
            new_timestamp = now - timedelta(days=days_ago, hours=hours_offset)
            new_date = new_timestamp.date()
            
            conn.execute(
                text("UPDATE transactions SET timestamp = :ts, date = :dt WHERE id = :id"),
                {"ts": new_timestamp.isoformat(), "dt": new_date.isoformat(), "id": txn_id}
            )
        
        # Update JHB transactions (spread over 30 days, 1-2 per day)
        for i, txn_id in enumerate(jhb_ids):
            days_ago = 30 - (i % 30)
            hours_offset = (i % 3) * 8 + 4  # Different time than HQ
            new_timestamp = now - timedelta(days=days_ago, hours=hours_offset)
            new_date = new_timestamp.date()
            
            conn.execute(
                text("UPDATE transactions SET timestamp = :ts, date = :dt WHERE id = :id"),
                {"ts": new_timestamp.isoformat(), "dt": new_date.isoformat(), "id": txn_id}
            )
        
        conn.commit()
        print(f"✅ Updated {total} transactions to recent dates (last 30 days)")
        
        # Verify
        result = conn.execute(text("SELECT MIN(timestamp), MAX(timestamp) FROM transactions"))
        min_date, max_date = result.fetchone()
        print(f"Date range: {min_date} to {max_date}")

if __name__ == "__main__":
    update_transaction_dates()
