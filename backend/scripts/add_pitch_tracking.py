"""
Add pitch tracking columns to opportunities table.
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.database import engine
from sqlalchemy import text

def add_pitch_tracking_columns():
    """Add pitch_status, pitched_at, won_at, lost_at, pitch_notes columns."""
    
    with engine.connect() as conn:
        # Check if columns already exist
        result = conn.execute(text("PRAGMA table_info(opportunities)"))
        existing_columns = [row[1] for row in result.fetchall()]
        
        print(f"Existing columns: {existing_columns}")
        
        # Add pitch_status column
        if 'pitch_status' not in existing_columns:
            print("Adding pitch_status column...")
            conn.execute(text("""
                ALTER TABLE opportunities 
                ADD COLUMN pitch_status TEXT DEFAULT 'not_pitched'
            """))
            conn.commit()
            print("✓ Added pitch_status")
        else:
            print("✓ pitch_status already exists")
        
        # Add pitched_at column
        if 'pitched_at' not in existing_columns:
            print("Adding pitched_at column...")
            conn.execute(text("""
                ALTER TABLE opportunities 
                ADD COLUMN pitched_at TEXT
            """))
            conn.commit()
            print("✓ Added pitched_at")
        else:
            print("✓ pitched_at already exists")
        
        # Add won_at column
        if 'won_at' not in existing_columns:
            print("Adding won_at column...")
            conn.execute(text("""
                ALTER TABLE opportunities 
                ADD COLUMN won_at TEXT
            """))
            conn.commit()
            print("✓ Added won_at")
        else:
            print("✓ won_at already exists")
        
        # Add lost_at column
        if 'lost_at' not in existing_columns:
            print("Adding lost_at column...")
            conn.execute(text("""
                ALTER TABLE opportunities 
                ADD COLUMN lost_at TEXT
            """))
            conn.commit()
            print("✓ Added lost_at")
        else:
            print("✓ lost_at already exists")
        
        # Add pitch_notes column
        if 'pitch_notes' not in existing_columns:
            print("Adding pitch_notes column...")
            conn.execute(text("""
                ALTER TABLE opportunities 
                ADD COLUMN pitch_notes TEXT
            """))
            conn.commit()
            print("✓ Added pitch_notes")
        else:
            print("✓ pitch_notes already exists")
        
        print("\n✅ All pitch tracking columns ready!")

if __name__ == "__main__":
    add_pitch_tracking_columns()
