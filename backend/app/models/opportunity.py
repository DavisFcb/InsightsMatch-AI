from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from datetime import datetime
from app.core.database import Base


class Opportunity(Base):
    """
    AI-detected business opportunities shown as Tinder-style cards.
    Examples: Forex hedging, payment optimization, supplier diversification.
    """
    __tablename__ = "opportunities"

    id = Column(Integer, primary_key=True, index=True)
    opportunity_type = Column(String, nullable=False, index=True)  # 'forex_hedging', 'payment_optimization', etc.
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    potential_value = Column(Float)  # Estimated value in ZAR
    priority = Column(String, nullable=False)  # 'low', 'medium', 'high', 'critical'
    
    # AI-generated insights
    insight_summary = Column(String, nullable=False)  # Main insight for the card
    recommended_action = Column(String, nullable=False)  # What should they do
    data_points = Column(String)  # JSON array of supporting data points
    
    # Status
    is_active = Column(Boolean, default=True)  # Show in swipe deck
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=True)  # Optional expiry for time-sensitive opportunities


class OpportunitySwipe(Base):
    """
    Tracks business unit interactions with opportunities.
    Records: interested, not_now, dismissed actions.
    """
    __tablename__ = "opportunity_swipes"

    id = Column(Integer, primary_key=True, index=True)
    opportunity_id = Column(Integer, ForeignKey('opportunities.id'), nullable=False, index=True)
    business_unit_id = Column(String, nullable=False, index=True)  # 'HQ' or 'JHB'
    action = Column(String, nullable=False)  # 'interested', 'not_now', 'dismissed'
    
    # Track when and by whom
    swiped_at = Column(DateTime, default=datetime.utcnow, index=True)
    notes = Column(String, nullable=True)  # Optional notes from business
