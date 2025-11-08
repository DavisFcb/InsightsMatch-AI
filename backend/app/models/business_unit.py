from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.core.database import Base


class BusinessUnit(Base):
    """
    Represents a business unit (HQ or Branch).
    Replaces the old mock 'Business' concept.
    """
    __tablename__ = "business_units"

    id = Column(Integer, primary_key=True, index=True)
    unit_id = Column(String, unique=True, index=True, nullable=False)  # 'HQ' or 'JHB'
    name = Column(String, nullable=False)  # 'Head Office' or 'Johannesburg Branch'
    account_code = Column(String, nullable=False)  # 'HO' or 'JHB01' - matches Azure transaction.account
    currency = Column(String, nullable=False)  # 'GBP' or 'ZAR'
    balance = Column(Float, default=0.0)
    
    # Location data
    location_city = Column(String)
    latitude = Column(Float)  # Renamed for Azure consistency
    longitude = Column(Float)  # Renamed for Azure consistency
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
