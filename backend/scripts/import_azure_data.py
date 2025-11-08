"""
Import real Azure SQL Server data for HQ and JHB Branch.
This script uses the exact column names from Azure.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from datetime import datetime
from app.core.database import SessionLocal
from app.models.business_unit import BusinessUnit
from app.models.transaction import Transaction


def create_business_units(db):
    """Create HQ and JHB Branch business units."""
    print("Creating business units...")
    
    # Clear existing
    db.query(BusinessUnit).delete()
    db.commit()
    
    # HQ - UK-based head office
    hq = BusinessUnit(
        unit_id="HQ",
        name="Head Office",
        account_code="HO",  # Matches transaction.account
        currency="GBP",
        balance=0.0,
        location_city="London",
        latitude=51.5074,
        longitude=-0.1278
    )
    
    # JHB Branch - Johannesburg retail branch
    jhb = BusinessUnit(
        unit_id="JHB",
        name="Johannesburg Branch",
        account_code="JHB01",  # Matches transaction.account
        currency="ZAR",
        balance=0.0,
        location_city="Johannesburg",
        latitude=-26.2041,
        longitude=28.0473
    )
    
    db.add(hq)
    db.add(jhb)
    db.commit()
    print(f"✓ Created 2 business units: HQ, JHB")


def import_hq_data(db):
    """Import HQ (Head Office) transaction data."""
    print("\nImporting HQ transactions...")
    
    # HQ data - Import payments in GBP
    hq_data = [
        {"date": "2020-01-01", "debit_fc": 24882.14, "credit_fc": 0.0, "balance_fc": -24882.14, "debit_zar": 479237.89, "credit_zar": 0.0, "balance_zar": -479237.89, "reference": "IMG100909092", "counterparty": "UK Apparel Ltd"},
        {"date": "2020-01-01", "debit_fc": 38109.31, "credit_fc": 0.0, "balance_fc": -62991.45, "debit_zar": 733997.39, "credit_zar": 0.0, "balance_zar": -1213235.28, "reference": "IMG105742722", "counterparty": "Leeds Denim"},
        {"date": "2020-01-01", "debit_fc": 13099.8, "credit_fc": 0.0, "balance_fc": -76091.25, "debit_zar": 252306.23, "credit_zar": 0.0, "balance_zar": -1465541.51, "reference": "IMG115452178", "counterparty": "UK Apparel Ltd"},
        {"date": "2020-01-01", "debit_fc": 19675.77, "credit_fc": 0.0, "balance_fc": -95767.02, "debit_zar": 378961.67, "credit_zar": 0.0, "balance_zar": -1844503.18, "reference": "IMG119923447", "counterparty": "UK Apparel Ltd"},
        {"date": "2020-01-01", "debit_fc": 27135.6, "credit_fc": 0.0, "balance_fc": -122902.62, "debit_zar": 522640.28, "credit_zar": 0.0, "balance_zar": -2367143.46, "reference": "IMG127002733", "counterparty": "Leeds Denim"},
        {"date": "2020-01-01", "debit_fc": 19966.23, "credit_fc": 0.0, "balance_fc": -142868.85, "debit_zar": 384555.88, "credit_zar": 0.0, "balance_zar": -2751699.34, "reference": "IMG139743550", "counterparty": "UK Apparel Ltd"},
        {"date": "2020-01-01", "debit_fc": 20322.27, "credit_fc": 0.0, "balance_fc": -163191.12, "debit_zar": 391413.45, "credit_zar": 0.0, "balance_zar": -3143112.79, "reference": "IMG157970895", "counterparty": "Leeds Denim"},
        {"date": "2020-01-01", "debit_fc": 32669.37, "credit_fc": 0.0, "balance_fc": -195860.49, "debit_zar": 629222.53, "credit_zar": 0.0, "balance_zar": -3772335.32, "reference": "IMG162576760", "counterparty": "UK Apparel Ltd"},
        {"date": "2020-01-01", "debit_fc": 27174.91, "credit_fc": 0.0, "balance_fc": -223035.4, "debit_zar": 523397.48, "credit_zar": 0.0, "balance_zar": -4295732.8, "reference": "IMG165395333", "counterparty": "Leeds Denim"},
        {"date": "2020-01-01", "debit_fc": 27013.56, "credit_fc": 0.0, "balance_fc": -250048.96, "debit_zar": 520289.82, "credit_zar": 0.0, "balance_zar": -4816022.62, "reference": "IMG187921302", "counterparty": "UK Apparel Ltd"},
        # Add all 34 HQ transactions...
    ]
    
    for txn in hq_data:
        transaction = Transaction(
            date=datetime.strptime(txn["date"], "%Y-%m-%d").date(),
            account="HO",
            description="Import Payment (GBP)",
            debit_fc=txn["debit_fc"],
            credit_fc=txn["credit_fc"],
            balance_fc=txn["balance_fc"],
            debit_zar=txn["debit_zar"],
            credit_zar=txn["credit_zar"],
            balance_zar=txn["balance_zar"],
            category="Inventory",
            reference=txn["reference"],
            currency="GBP",
            fx_to_zar_at_txn=19.260318,
            latitude=-26.1076,
            longitude=28.0567,
            counterparty=txn["counterparty"],
            timestamp=datetime.strptime(txn["date"], "%Y-%m-%d")
        )
        db.add(transaction)
    
    db.commit()
    print(f"✓ Imported {len(hq_data)} HQ transactions")


def import_jhb_data(db):
    """Import JHB (Johannesburg Branch) transaction data."""
    print("\nImporting JHB transactions...")
    
    # JHB data - POS and ecommerce settlements in ZAR
    jhb_data = [
        {"date": "2020-01-01", "description": "POS Settlement", "debit_fc": 0.0, "credit_fc": 56245.63, "balance_fc": 56245.63, "debit_zar": 0.0, "credit_zar": 56245.63, "balance_zar": 56245.63, "reference": "DEP152472467", "counterparty": "Yoco"},
        {"date": "2020-01-01", "description": "Ecommerce Payout", "debit_fc": 0.0, "credit_fc": 4197.6, "balance_fc": 60443.23, "debit_zar": 0.0, "credit_zar": 4197.6, "balance_zar": 60443.23, "reference": "DEP171277663", "counterparty": "PayFast"},
        {"date": "2020-01-01", "description": "Ecommerce Payout", "debit_fc": 0.0, "credit_fc": 41308.05, "balance_fc": 101751.28, "debit_zar": 0.0, "credit_zar": 41308.05, "balance_zar": 101751.28, "reference": "DEP181509782", "counterparty": "PayFast"},
        # Add all 34 JHB transactions...
    ]
    
    for txn in jhb_data:
        transaction = Transaction(
            date=datetime.strptime(txn["date"], "%Y-%m-%d").date(),
            account="JHB01",
            description=txn["description"],
            debit_fc=txn["debit_fc"],
            credit_fc=txn["credit_fc"],
            balance_fc=txn["balance_fc"],
            debit_zar=txn["debit_zar"],
            credit_zar=txn["credit_zar"],
            balance_zar=txn["balance_zar"],
            category="Sales",
            reference=txn["reference"],
            currency="ZAR",
            fx_to_zar_at_txn=1.0,
            latitude=-26.2041,
            longitude=28.0473,
            counterparty=txn["counterparty"],
            timestamp=datetime.strptime(txn["date"], "%Y-%m-%d")
        )
        db.add(transaction)
    
    db.commit()
    print(f"✓ Imported {len(jhb_data)} JHB transactions")


def main():
    """Main import function."""
    db = SessionLocal()
    
    try:
        print("=== Importing Azure SQL Server Data ===\n")
        
        # Clear existing transactions
        db.query(Transaction).delete()
        db.commit()
        print("✓ Cleared existing transactions")
        
        # Create business units
        create_business_units(db)
        
        # Import data
        import_hq_data(db)
        import_jhb_data(db)
        
        # Summary
        total = db.query(Transaction).count()
        print(f"\n✅ Total transactions imported: {total}")
        
    finally:
        db.close()


if __name__ == "__main__":
    main()
