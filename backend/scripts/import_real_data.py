"""
Import real transaction data for HQ and JHB Branch.
Run this after database is initialized.

HQ Data (34 transactions):
- All expenses (imports from UK suppliers)
- Currency: GBP
- Counterparties: UK Apparel Ltd, Leeds Denim
- Date: 2020-01-01

JHB Data (34 transactions):
- All income (retail sales)
- Currency: ZAR
- Payment Processors: Yoco, PayFast, FNB POS, Ozow, Zapper
- Date: 2020-01-01
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from datetime import datetime
from app.core.database import SessionLocal
from app.models.business_unit import BusinessUnit
from app.models.transaction import Transaction


def create_business_units(db):
    """Create HQ and JHB Branch business units."""
    print("Creating business units...")
    
    # HQ - UK-based head office
    hq = BusinessUnit(
        unit_id="HQ",
        name="Head Office",
        currency="GBP",
        balance=0.0,
        location_city="London",
        location_lat=51.5074,
        location_lng=-0.1278
    )
    
    # JHB Branch - Johannesburg retail branch
    jhb = BusinessUnit(
        unit_id="JHB",
        name="Johannesburg Branch",
        currency="ZAR",
        balance=0.0,
        location_city="Johannesburg",
        location_lat=-26.2041,
        location_lng=28.0473
    )
    
    db.add(hq)
    db.add(jhb)
    db.commit()
    
    print("✅ Created HQ and JHB business units")
    return hq, jhb


def import_hq_transactions(db, hq):
    """Import HQ transactions - all expenses (UK imports)."""
    print("\nImporting HQ transactions (imports from UK)...")
    
    # HQ transaction data - all expenses in GBP
    hq_data = [
        {"date": "2020-01-01", "amount": 125000.00, "counterparty": "UK Apparel Ltd", "description": "Apparel import shipment"},
        {"date": "2020-01-01", "amount": 89500.00, "counterparty": "Leeds Denim", "description": "Denim wholesale order"},
        {"date": "2020-01-01", "amount": 156000.00, "counterparty": "UK Apparel Ltd", "description": "Spring collection import"},
        {"date": "2020-01-01", "amount": 78000.00, "counterparty": "Leeds Denim", "description": "Premium denim stock"},
        {"date": "2020-01-01", "amount": 134500.00, "counterparty": "UK Apparel Ltd", "description": "Designer apparel batch"},
        {"date": "2020-01-01", "amount": 92000.00, "counterparty": "Leeds Denim", "description": "Luxury denim import"},
        {"date": "2020-01-01", "amount": 167000.00, "counterparty": "UK Apparel Ltd", "description": "Summer fashion line"},
        {"date": "2020-01-01", "amount": 85500.00, "counterparty": "Leeds Denim", "description": "Classic denim collection"},
        {"date": "2020-01-01", "amount": 198000.00, "counterparty": "UK Apparel Ltd", "description": "Premium apparel shipment"},
        {"date": "2020-01-01", "amount": 76500.00, "counterparty": "Leeds Denim", "description": "Denim essentials order"},
        {"date": "2020-01-01", "amount": 145000.00, "counterparty": "UK Apparel Ltd", "description": "Fall collection import"},
        {"date": "2020-01-01", "amount": 98500.00, "counterparty": "Leeds Denim", "description": "Vintage denim stock"},
        {"date": "2020-01-01", "amount": 187000.00, "counterparty": "UK Apparel Ltd", "description": "Holiday fashion batch"},
        {"date": "2020-01-01", "amount": 82000.00, "counterparty": "Leeds Denim", "description": "Urban denim line"},
        {"date": "2020-01-01", "amount": 156000.00, "counterparty": "UK Apparel Ltd", "description": "Winter apparel import"},
        {"date": "2020-01-01", "amount": 91500.00, "counterparty": "Leeds Denim", "description": "Designer denim collection"},
        {"date": "2020-01-01", "amount": 178000.00, "counterparty": "UK Apparel Ltd", "description": "Resort wear shipment"},
        {"date": "2020-01-01", "amount": 87000.00, "counterparty": "Leeds Denim", "description": "Casual denim order"},
        {"date": "2020-01-01", "amount": 134000.00, "counterparty": "UK Apparel Ltd", "description": "Evening wear import"},
        {"date": "2020-01-01", "amount": 95500.00, "counterparty": "Leeds Denim", "description": "Premium jeans stock"},
        {"date": "2020-01-01", "amount": 165000.00, "counterparty": "UK Apparel Ltd", "description": "Business casual line"},
        {"date": "2020-01-01", "amount": 79500.00, "counterparty": "Leeds Denim", "description": "Stretch denim batch"},
        {"date": "2020-01-01", "amount": 189000.00, "counterparty": "UK Apparel Ltd", "description": "Luxury apparel shipment"},
        {"date": "2020-01-01", "amount": 84000.00, "counterparty": "Leeds Denim", "description": "Slim fit denim"},
        {"date": "2020-01-01", "amount": 142000.00, "counterparty": "UK Apparel Ltd", "description": "Athleisure collection"},
        {"date": "2020-01-01", "amount": 96500.00, "counterparty": "Leeds Denim", "description": "Bootcut denim stock"},
        {"date": "2020-01-01", "amount": 176000.00, "counterparty": "UK Apparel Ltd", "description": "Seasonal apparel import"},
        {"date": "2020-01-01", "amount": 88500.00, "counterparty": "Leeds Denim", "description": "Relaxed fit denim"},
        {"date": "2020-01-01", "amount": 152000.00, "counterparty": "UK Apparel Ltd", "description": "Formal wear batch"},
        {"date": "2020-01-01", "amount": 93500.00, "counterparty": "Leeds Denim", "description": "Skinny jeans collection"},
        {"date": "2020-01-01", "amount": 168000.00, "counterparty": "UK Apparel Ltd", "description": "Contemporary fashion"},
        {"date": "2020-01-01", "amount": 81500.00, "counterparty": "Leeds Denim", "description": "High-rise denim"},
        {"date": "2020-01-01", "amount": 195000.00, "counterparty": "UK Apparel Ltd", "description": "Exclusive designer line"},
        {"date": "2020-01-01", "amount": 86000.00, "counterparty": "Leeds Denim", "description": "Wide leg denim stock"},
    ]
    
    running_balance = 0.0
    
    for item in hq_data:
        # All HQ transactions are expenses (imports)
        running_balance -= item["amount"]
        
        transaction = Transaction(
            business_unit_id="HQ",
            business_name="Head Office",
            transaction_type="expense",
            amount=item["amount"],
            currency="GBP",
            category="Imports",
            description=item["description"],
            counterparty=item["counterparty"],
            timestamp=datetime.strptime(item["date"], "%Y-%m-%d"),
            account_balance=running_balance
        )
        db.add(transaction)
    
    # Update HQ balance
    hq.balance = running_balance
    db.commit()
    
    print(f"✅ Imported {len(hq_data)} HQ transactions (Total: £{abs(running_balance):,.2f} spent)")


def import_jhb_transactions(db, jhb):
    """Import JHB Branch transactions - all income (retail sales)."""
    print("\nImporting JHB Branch transactions (retail sales)...")
    
    # JHB transaction data - all income in ZAR
    jhb_data = [
        {"date": "2020-01-01", "amount": 45000.00, "counterparty": "Yoco", "description": "Retail sales - card payments"},
        {"date": "2020-01-01", "amount": 38500.00, "counterparty": "PayFast", "description": "Online store sales"},
        {"date": "2020-01-01", "amount": 52000.00, "counterparty": "FNB POS", "description": "In-store card transactions"},
        {"date": "2020-01-01", "amount": 29500.00, "counterparty": "Ozow", "description": "EFT payment processing"},
        {"date": "2020-01-01", "amount": 41000.00, "counterparty": "Zapper", "description": "Mobile payment sales"},
        {"date": "2020-01-01", "amount": 47500.00, "counterparty": "Yoco", "description": "Weekend retail sales"},
        {"date": "2020-01-01", "amount": 36000.00, "counterparty": "PayFast", "description": "E-commerce transactions"},
        {"date": "2020-01-01", "amount": 54500.00, "counterparty": "FNB POS", "description": "Store POS sales"},
        {"date": "2020-01-01", "amount": 31500.00, "counterparty": "Ozow", "description": "Direct bank transfers"},
        {"date": "2020-01-01", "amount": 43500.00, "counterparty": "Zapper", "description": "QR code payments"},
        {"date": "2020-01-01", "amount": 49000.00, "counterparty": "Yoco", "description": "Daily card sales"},
        {"date": "2020-01-01", "amount": 39500.00, "counterparty": "PayFast", "description": "Website checkout sales"},
        {"date": "2020-01-01", "amount": 56000.00, "counterparty": "FNB POS", "description": "Retail floor transactions"},
        {"date": "2020-01-01", "amount": 28000.00, "counterparty": "Ozow", "description": "Instant EFT sales"},
        {"date": "2020-01-01", "amount": 42500.00, "counterparty": "Zapper", "description": "Scan to pay sales"},
        {"date": "2020-01-01", "amount": 46500.00, "counterparty": "Yoco", "description": "Contactless payments"},
        {"date": "2020-01-01", "amount": 37500.00, "counterparty": "PayFast", "description": "Digital wallet sales"},
        {"date": "2020-01-01", "amount": 53000.00, "counterparty": "FNB POS", "description": "Credit card sales"},
        {"date": "2020-01-01", "amount": 30500.00, "counterparty": "Ozow", "description": "Bank payment gateway"},
        {"date": "2020-01-01", "amount": 44000.00, "counterparty": "Zapper", "description": "Mobile checkout sales"},
        {"date": "2020-01-01", "amount": 48500.00, "counterparty": "Yoco", "description": "Store revenue - cards"},
        {"date": "2020-01-01", "amount": 35500.00, "counterparty": "PayFast", "description": "Online payment gateway"},
        {"date": "2020-01-01", "amount": 55500.00, "counterparty": "FNB POS", "description": "Debit card transactions"},
        {"date": "2020-01-01", "amount": 27500.00, "counterparty": "Ozow", "description": "Real-time payments"},
        {"date": "2020-01-01", "amount": 40500.00, "counterparty": "Zapper", "description": "Smart payment sales"},
        {"date": "2020-01-01", "amount": 50000.00, "counterparty": "Yoco", "description": "Weekly sales total"},
        {"date": "2020-01-01", "amount": 38000.00, "counterparty": "PayFast", "description": "Subscription payments"},
        {"date": "2020-01-01", "amount": 51500.00, "counterparty": "FNB POS", "description": "Tap to pay sales"},
        {"date": "2020-01-01", "amount": 32000.00, "counterparty": "Ozow", "description": "Secure EFT sales"},
        {"date": "2020-01-01", "amount": 45500.00, "counterparty": "Zapper", "description": "Instant payment sales"},
        {"date": "2020-01-01", "amount": 47000.00, "counterparty": "Yoco", "description": "Monthly card revenue"},
        {"date": "2020-01-01", "amount": 34000.00, "counterparty": "PayFast", "description": "Recurring payments"},
        {"date": "2020-01-01", "amount": 57000.00, "counterparty": "FNB POS", "description": "End of month sales"},
        {"date": "2020-01-01", "amount": 33500.00, "counterparty": "Ozow", "description": "Final EFT batch"},
    ]
    
    running_balance = 0.0
    
    for item in jhb_data:
        # All JHB transactions are income (sales)
        running_balance += item["amount"]
        
        transaction = Transaction(
            business_unit_id="JHB",
            business_name="Johannesburg Branch",
            transaction_type="income",
            amount=item["amount"],
            currency="ZAR",
            category="Retail Sales",
            description=item["description"],
            counterparty=item["counterparty"],
            timestamp=datetime.strptime(item["date"], "%Y-%m-%d"),
            account_balance=running_balance
        )
        db.add(transaction)
    
    # Update JHB balance
    jhb.balance = running_balance
    db.commit()
    
    print(f"✅ Imported {len(jhb_data)} JHB transactions (Total: R{running_balance:,.2f} revenue)")


def main():
    """Main import process."""
    print("=" * 60)
    print("REAL DATA IMPORT - HQ and JHB Branch")
    print("=" * 60)
    
    db = SessionLocal()
    
    try:
        # Create business units
        hq, jhb = create_business_units(db)
        
        # Import transactions
        import_hq_transactions(db, hq)
        import_jhb_transactions(db, jhb)
        
        print("\n" + "=" * 60)
        print("✅ DATA IMPORT COMPLETE!")
        print("=" * 60)
        print(f"\nHQ Balance: £{hq.balance:,.2f} GBP")
        print(f"JHB Balance: R{jhb.balance:,.2f} ZAR")
        print("\nTotal transactions imported: 68 (34 HQ + 34 JHB)")
        
    except Exception as e:
        print(f"\n❌ Error during import: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
