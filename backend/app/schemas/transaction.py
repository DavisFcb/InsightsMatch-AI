from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date


# Transaction Schemas (Azure SQL Server compatible)
class TransactionBase(BaseModel):
    """Base schema matching Azure SQL Server structure."""
    date: date
    account: str  # 'HO' or 'JHB01'
    description: str
    debit_fc: float = 0.0
    credit_fc: float = 0.0
    balance_fc: float
    debit_zar: float = 0.0
    credit_zar: float = 0.0
    balance_zar: float
    category: str
    reference: str
    currency: str  # 'GBP' or 'ZAR'
    fx_to_zar_at_txn: float
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    counterparty: str


class TransactionCreate(TransactionBase):
    """Create new transaction."""
    timestamp: Optional[datetime] = None


class TransactionResponse(TransactionBase):
    """Transaction response with computed fields."""
    id: int
    timestamp: datetime
    
    # Computed fields for backward compatibility
    business_unit_id: str
    business_name: str
    transaction_type: str
    amount: float
    account_balance: float

    class Config:
        from_attributes = True


# Alert Schemas
class AlertBase(BaseModel):
    business_unit_id: str
    business_name: str
    alert_type: str
    severity: str = Field(..., pattern="^(low|medium|high|critical)$")
    title: str
    description: str
    recommended_action: Optional[str] = None


class AlertCreate(AlertBase):
    transaction_id: Optional[int] = None
    amount: Optional[float] = None
    metadata_json: Optional[str] = None


class AlertResponse(AlertBase):
    id: int
    detected_at: datetime
    is_read: bool
    is_resolved: bool
    resolved_at: Optional[datetime] = None
    transaction_id: Optional[int] = None
    amount: Optional[float] = None
    metadata_json: Optional[str] = None

    class Config:
        from_attributes = True


class AlertUpdate(BaseModel):
    is_read: Optional[bool] = None
    is_resolved: Optional[bool] = None


# Analytics Schemas
class CashFlowSummary(BaseModel):
    total_income: float
    total_expenses: float
    net_cash_flow: float
    transaction_count: int
    avg_transaction_size: float
    period_start: datetime
    period_end: datetime


class AnomalyDetectionResult(BaseModel):
    has_anomaly: bool
    anomaly_score: float
    threshold: float
    description: str


class DashboardStats(BaseModel):
    current_balance: float
    total_alerts: int
    unread_alerts: int
    critical_alerts: int
    today_income: float
    today_expenses: float
    week_income: float
    week_expenses: float
    month_income: float
    month_expenses: float
    recent_transactions_count: int
