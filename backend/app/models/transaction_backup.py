from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    business_unit_id = Column(String, index=True, nullable=False)  # 'HQ' or 'JHB'
    business_name = Column(String, nullable=False)  # For backward compatibility
    transaction_type = Column(String, nullable=False)  # 'income' or 'expense'
    amount = Column(Float, nullable=False)
    currency = Column(String, nullable=False)  # 'GBP' or 'ZAR'
    category = Column(String, nullable=False)
    description = Column(String)
    counterparty = Column(String)  # Supplier/Customer name (replaces merchant)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    account_balance = Column(Float)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    business_unit_id = Column(String, index=True, nullable=False)  # 'HQ' or 'JHB'
    business_name = Column(String, nullable=False)  # For backward compatibility
    alert_type = Column(String, nullable=False)  # 'anomaly', 'threshold_breach', 'cash_flow_dip', 'large_transaction'
    severity = Column(String, nullable=False)  # 'low', 'medium', 'high', 'critical'
    title = Column(String, nullable=False)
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
