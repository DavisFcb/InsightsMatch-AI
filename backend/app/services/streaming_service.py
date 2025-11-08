import random
from datetime import datetime, timedelta
from typing import List, Dict
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.models.transaction import Transaction
from app.services.anomaly_service import AnomalyDetectionService
from app.core.database import SessionLocal
import asyncio


class TransactionStreamingService:
    """
    Simulates real-time transaction streaming using APScheduler.
    Generates mock transactions every few seconds for demo purposes.
    """
    
    def __init__(self):
        self.scheduler = AsyncIOScheduler()
        self.is_running = False
        self.websocket_manager = None
        
        # Mock business data
        self.businesses = [
            {"id": "BUS001", "name": "Tech Startup Inc", "balance": 50000},
            {"id": "BUS002", "name": "Local Coffee Shop", "balance": 25000},
            {"id": "BUS003", "name": "Consulting Firm LLC", "balance": 75000},
            {"id": "BUS004", "name": "E-commerce Store", "balance": 100000},
        ]
        
        # Transaction categories and merchants
        self.expense_categories = {
            "Rent": ["Property Management Co", "Landlord Services"],
            "Utilities": ["Electric Company", "Water District", "Internet Provider"],
            "Payroll": ["Employee Wages", "Contractor Payment"],
            "Supplies": ["Office Depot", "Amazon Business", "Staples"],
            "Marketing": ["Google Ads", "Facebook Ads", "Marketing Agency"],
            "Travel": ["United Airlines", "Marriott Hotels", "Uber"],
            "Software": ["Microsoft 365", "Adobe Creative Cloud", "AWS"],
            "Insurance": ["Business Insurance Co", "Health Insurance Provider"],
        }
        
        self.income_categories = {
            "Sales": ["Customer Payment", "Online Order", "Retail Sale"],
            "Services": ["Consulting Fee", "Professional Services", "Subscription"],
            "Investment": ["Interest Income", "Dividend Payment"],
            "Refund": ["Tax Refund", "Vendor Refund"],
        }
    
    def start(self, websocket_manager=None):
        """Start the transaction streaming service."""
        if not self.is_running:
            self.websocket_manager = websocket_manager
            # Generate transaction every 5 seconds
            self.scheduler.add_job(
                self._generate_transaction,
                'interval',
                minutes=30,
                id='transaction_generator'
            )
            self.scheduler.start()
            self.is_running = True
            print("✅ Transaction streaming service started")
    
    def stop(self):
        """Stop the transaction streaming service."""
        if self.is_running:
            self.scheduler.shutdown()
            self.is_running = False
            print("🛑 Transaction streaming service stopped")
    
    async def _generate_transaction(self):
        """Generate a random mock transaction."""
        try:
            db = SessionLocal()
            
            # Select random business
            business = random.choice(self.businesses)
            
            # Determine transaction type (70% expense, 30% income for realism)
            transaction_type = 'expense' if random.random() < 0.7 else 'income'
            
            if transaction_type == 'expense':
                category = random.choice(list(self.expense_categories.keys()))
                merchant = random.choice(self.expense_categories[category])
                # Most expenses are small, but occasional large ones
                if random.random() < 0.05:  # 5% chance of large expense
                    amount = round(random.uniform(8000, 15000), 2)
                else:
                    amount = round(random.uniform(50, 2000), 2)
                business["balance"] -= amount
            else:
                category = random.choice(list(self.income_categories.keys()))
                merchant = random.choice(self.income_categories[category])
                # Income varies more widely
                if random.random() < 0.1:  # 10% chance of large income
                    amount = round(random.uniform(10000, 25000), 2)
                else:
                    amount = round(random.uniform(500, 5000), 2)
                business["balance"] += amount
            
            # Create transaction
            transaction = Transaction(
                business_id=business["id"],
                business_name=business["name"],
                transaction_type=transaction_type,
                amount=amount,
                category=category,
                description=f"{category} transaction",
                merchant=merchant,
                timestamp=datetime.utcnow(),
                account_balance=business["balance"]
            )
            
            db.add(transaction)
            db.commit()
            db.refresh(transaction)
            
            # Run anomaly detection
            anomaly_service = AnomalyDetectionService(db)
            alerts = anomaly_service.analyze_transaction(transaction)
            
            # Broadcast transaction via WebSocket
            if self.websocket_manager:
                transaction_data = {
                    "type": "transaction",
                    "data": {
                        "id": transaction.id,
                        "business_id": transaction.business_id,
                        "business_name": transaction.business_name,
                        "transaction_type": transaction.transaction_type,
                        "amount": transaction.amount,
                        "category": transaction.category,
                        "merchant": transaction.merchant,
                        "timestamp": transaction.timestamp.isoformat(),
                        "account_balance": transaction.account_balance,
                    }
                }
                await self.websocket_manager.broadcast(transaction_data)
                
                # Broadcast alerts if any
                for alert in alerts:
                    alert_data = {
                        "type": "alert",
                        "data": {
                            "id": alert.id,
                            "business_id": alert.business_id,
                            "business_name": alert.business_name,
                            "alert_type": alert.alert_type,
                            "severity": alert.severity,
                            "title": alert.title,
                            "description": alert.description,
                            "recommended_action": alert.recommended_action,
                            "detected_at": alert.detected_at.isoformat(),
                            "amount": alert.amount,
                        }
                    }
                    await self.websocket_manager.broadcast(alert_data)
            
            print(f"💰 Generated {transaction_type}: ${amount:.2f} for {business['name']} (Balance: ${business['balance']:.2f})")
            if alerts:
                print(f"⚠️  Generated {len(alerts)} alert(s)")
            
            db.close()
            
        except Exception as e:
            print(f"❌ Error generating transaction: {e}")
            if 'db' in locals():
                db.close()
    
    async def generate_initial_data(self, days: int = 30):
        """Generate initial historical data for testing."""
        db = SessionLocal()
        
        try:
            print(f"📊 Generating {days} days of historical data...")
            
            for business in self.businesses:
                # Generate 5-15 transactions per day
                for day in range(days):
                    num_transactions = random.randint(5, 15)
                    
                    for _ in range(num_transactions):
                        # Random timestamp within the day
                        timestamp = datetime.utcnow() - timedelta(
                            days=days-day,
                            hours=random.randint(0, 23),
                            minutes=random.randint(0, 59)
                        )
                        
                        transaction_type = 'expense' if random.random() < 0.65 else 'income'
                        
                        if transaction_type == 'expense':
                            category = random.choice(list(self.expense_categories.keys()))
                            merchant = random.choice(self.expense_categories[category])
                            amount = round(random.uniform(50, 1500), 2)
                            business["balance"] -= amount
                        else:
                            category = random.choice(list(self.income_categories.keys()))
                            merchant = random.choice(self.income_categories[category])
                            amount = round(random.uniform(500, 4000), 2)
                            business["balance"] += amount
                        
                        transaction = Transaction(
                            business_id=business["id"],
                            business_name=business["name"],
                            transaction_type=transaction_type,
                            amount=amount,
                            category=category,
                            description=f"{category} transaction",
                            merchant=merchant,
                            timestamp=timestamp,
                            account_balance=business["balance"]
                        )
                        
                        db.add(transaction)
            
            db.commit()
            print(f"✅ Historical data generation complete!")
            
        except Exception as e:
            print(f"❌ Error generating historical data: {e}")
            db.rollback()
        finally:
            db.close()


# Global instance
transaction_streaming_service = TransactionStreamingService()
