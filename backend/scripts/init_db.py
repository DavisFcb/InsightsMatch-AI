"""
Database initialization script
Creates tables and sets up the database schema
"""
import os
import sys

# Add parent directory to path to import app modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.database import engine, Base
from app.models.business_unit import BusinessUnit
from app.models.transaction import Transaction, Alert
from app.core.config import settings

def init_db():
    """Initialize the database by creating all tables."""
    print("=" * 60)
    print("Database Initialization Script")
    print("=" * 60)
    
    # Show which database we're using
    print(f"\n📊 Database URL: {settings.DATABASE_URL}")
    
    # Create database directory if using SQLite
    if settings.DATABASE_URL.startswith("sqlite"):
        db_path = settings.DATABASE_URL.replace("sqlite:///", "")
        db_dir = os.path.dirname(db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
            print(f"✅ Created directory: {db_dir}")
    
    # Create all tables
    print("\n🔨 Creating database tables...")
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Tables created successfully!")
        
        # List created tables
        print("\n📋 Created tables:")
        for table in Base.metadata.sorted_tables:
            print(f"   - {table.name}")
            
        print("\n" + "=" * 60)
        print("✅ Database initialization complete!")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Run 'python scripts/import_real_data.py' to load HQ and JHB data")
        print("2. Run 'python main.py' to start the backend server")
        print()
        
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        sys.exit(1)

if __name__ == "__main__":
    init_db()
