from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Date
from datetime import datetime
from app.core.database import Base


class Transaction(Base):
    """
    Transaction model matching exact Azure SQL Server schema.
    Supports both HQ (GBP imports) and JHB (ZAR sales) data.
    """
    __tablename__ = "transactions"

    # Primary key (added by database)
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # Date and Account
    date = Column(Date, nullable=False, index=True)  # Transaction date
    account = Column(String(10), nullable=False, index=True)  # 'HO' or 'JHB01'
    description = Column(String(255), nullable=False)  # 'Import Payment (GBP)', 'POS Settlement', etc.
    
    # Foreign Currency amounts (GBP for HQ, ZAR for JHB but stored as FC)
    debit_fc = Column(Float, default=0.0)
    credit_fc = Column(Float, default=0.0)
    balance_fc = Column(Float, nullable=False)
    
    # ZAR amounts (converted for HQ, native for JHB)
    debit_zar = Column(Float, default=0.0)
    credit_zar = Column(Float, default=0.0)
    balance_zar = Column(Float, nullable=False)
    
    # Metadata
    category = Column(String(50), nullable=False, index=True)  # 'Inventory', 'Sales'
    reference = Column(String(50), nullable=False, unique=True, index=True)  # Transaction reference
    currency = Column(String(3), nullable=False)  # 'GBP' or 'ZAR'
    fx_to_zar_at_txn = Column(Float, nullable=False)  # FX rate at transaction time
    
    # Geolocation
    latitude = Column(Float)
    longitude = Column(Float)
    
    # Counterparty
    counterparty = Column(String(255), nullable=False, index=True)  # Supplier or payment processor
    
    # Legacy field for compatibility (maps to date)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Derived properties for backward compatibility
    @property
    def business_unit_id(self):
        """Map account to business_unit_id for API compatibility."""
        if self.account == 'HO':
            return 'HQ'
        elif self.account == 'JHB01':
            return 'JHB'
        return self.account
    
    @property
    def business_name(self):
        """Map to business name."""
        if self.account == 'HO':
            return 'Head Office'
        elif self.account == 'JHB01':
            return 'Johannesburg Branch'
        return self.account
    
    @property
    def transaction_type(self):
        """Determine transaction type based on debit/credit."""
        if self.debit_fc > 0 or self.debit_zar > 0:
            return 'expense'  # Debit = money out
        else:
            return 'income'  # Credit = money in
    
    @property
    def amount(self):
        """Get transaction amount in ZAR."""
        if self.transaction_type == 'expense':
            return self.debit_zar
        else:
            return self.credit_zar
    
    @property
    def account_balance(self):
        """Get current balance in ZAR."""
        return self.balance_zar


class Alert(Base):
    """Alert model for anomaly detection and notifications."""
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    business_unit_id = Column(String(10), index=True, nullable=False)  # 'HQ' or 'JHB'
    business_name = Column(String(100), nullable=False)
    alert_type = Column(String(50), nullable=False)  # 'anomaly', 'threshold_breach', 'cash_flow_dip', 'large_transaction'
    severity = Column(String(20), nullable=False)  # 'low', 'medium', 'high', 'critical'
    title = Column(String(255), nullable=False)
    description = Column(String, nullable=False)
    recommended_action = Column(String)
    
    # Alert metadata
    detected_at = Column(DateTime, default=datetime.utcnow, index=True)
    is_read = Column(Boolean, default=False)
    is_resolved = Column(Boolean, default=False)
    resolved_at = Column(DateTime, nullable=True)
    
    # Related transaction info
    transaction_id = Column(Integer, nullable=True)
    amount = Column(Float, nullable=True)
    
    # Additional context
    metadata_json = Column(String, nullable=True)  # JSON string for additional data
