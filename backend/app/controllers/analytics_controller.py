from fastapi import APIRouter, Depends, HTTPException, Query, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import List, Optional
from datetime import datetime, timedelta
from app.core.database import get_database
from app.models.transaction import Transaction, Alert
from app.schemas.transaction import (
    TransactionCreate, TransactionResponse,
    AlertResponse, AlertUpdate, DashboardStats
)
from app.services.anomaly_service import AnomalyDetectionService
from app.services.websocket_service import websocket_manager

router = APIRouter()


# Helper function to map business_unit_id to account code
def get_account_code(business_unit_id: str) -> str:
    """Map business_unit_id (HQ/JHB) to account code (HO/JHB01)."""
    mapping = {
        'HQ': 'HO',
        'JHB': 'JHB01'
    }
    return mapping.get(business_unit_id, business_unit_id)


# ==================== Transaction Endpoints ====================

@router.post("/transactions", response_model=TransactionResponse, tags=["Transactions"])
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_database)
):
    """Create a new transaction and run anomaly detection."""
    try:
        # Create transaction
        db_transaction = Transaction(**transaction.dict())
        db.add(db_transaction)
        db.commit()
        db.refresh(db_transaction)
        
        # Run anomaly detection
        anomaly_service = AnomalyDetectionService(db)
        anomaly_service.analyze_transaction(db_transaction)
        
        return db_transaction
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/transactions", response_model=List[TransactionResponse], tags=["Transactions"])
def get_transactions(
    business_unit_id: Optional[str] = None,
    transaction_type: Optional[str] = None,
    limit: int = Query(100, le=500),
    skip: int = 0,
    db: Session = Depends(get_database)
):
    """Get transactions with optional filtering."""
    query = db.query(Transaction)
    
    if business_unit_id:
        account_code = get_account_code(business_unit_id)
        query = query.filter(Transaction.account == account_code)
    
    if transaction_type:
        # Filter by transaction_type: need to check debit/credit columns
        if transaction_type == 'expense':
            query = query.filter(Transaction.debit_zar > 0)
        elif transaction_type == 'income':
            query = query.filter(Transaction.credit_zar > 0)
    
    transactions = query.order_by(desc(Transaction.timestamp)).offset(skip).limit(limit).all()
    return transactions


@router.get("/transactions/{transaction_id}", response_model=TransactionResponse, tags=["Transactions"])
def get_transaction(transaction_id: int, db: Session = Depends(get_database)):
    """Get a specific transaction by ID."""
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction


# ==================== Alert Endpoints ====================

@router.get("/alerts", response_model=List[AlertResponse], tags=["Alerts"])
def get_alerts(
    business_unit_id: Optional[str] = None,
    severity: Optional[str] = None,
    is_read: Optional[bool] = None,
    is_resolved: Optional[bool] = None,
    limit: int = Query(100, le=500),
    skip: int = 0,
    db: Session = Depends(get_database)
):
    """Get alerts with optional filtering."""
    query = db.query(Alert)
    
    if business_unit_id:
        query = query.filter(Alert.business_unit_id == business_unit_id)
    
    if severity:
        query = query.filter(Alert.severity == severity)
    
    if is_read is not None:
        query = query.filter(Alert.is_read == is_read)
    
    if is_resolved is not None:
        query = query.filter(Alert.is_resolved == is_resolved)
    
    alerts = query.order_by(desc(Alert.detected_at)).offset(skip).limit(limit).all()
    return alerts


@router.get("/alerts/{alert_id}", response_model=AlertResponse, tags=["Alerts"])
def get_alert(alert_id: int, db: Session = Depends(get_database)):
    """Get a specific alert by ID."""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert


@router.patch("/alerts/{alert_id}", response_model=AlertResponse, tags=["Alerts"])
def update_alert(
    alert_id: int,
    alert_update: AlertUpdate,
    db: Session = Depends(get_database)
):
    """Update alert status (mark as read/resolved)."""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    if alert_update.is_read is not None:
        alert.is_read = alert_update.is_read
    
    if alert_update.is_resolved is not None:
        alert.is_resolved = alert_update.is_resolved
        if alert_update.is_resolved:
            alert.resolved_at = datetime.utcnow()
    
    db.commit()
    db.refresh(alert)
    return alert


@router.delete("/alerts/{alert_id}", tags=["Alerts"])
def delete_alert(alert_id: int, db: Session = Depends(get_database)):
    """Delete an alert."""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    db.delete(alert)
    db.commit()
    return {"message": "Alert deleted successfully"}


# ==================== Analytics Endpoints ====================

@router.get("/analytics/dashboard/{business_unit_id}", response_model=DashboardStats, tags=["Analytics"])
def get_dashboard_stats(business_unit_id: str, db: Session = Depends(get_database)):
    """Get comprehensive dashboard statistics for a business unit."""
    account_code = get_account_code(business_unit_id)
    
    # Get latest transaction for current balance
    latest_transaction = db.query(Transaction).filter(
        Transaction.account == account_code
    ).order_by(desc(Transaction.timestamp)).first()
    
    current_balance = latest_transaction.balance_zar if latest_transaction else 0
    
    # Get alert counts
    total_alerts = db.query(Alert).filter(Alert.business_unit_id == business_unit_id).count()
    unread_alerts = db.query(Alert).filter(
        Alert.business_unit_id == business_unit_id,
        Alert.is_read == False
    ).count()
    critical_alerts = db.query(Alert).filter(
        Alert.business_unit_id == business_unit_id,
        Alert.severity == 'critical',
        Alert.is_resolved == False
    ).count()
    
    # Time periods
    now = datetime.utcnow()
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    week_start = now - timedelta(days=7)
    month_start = now - timedelta(days=30)
    
    # Today's transactions - sum credits and debits
    today_income = db.query(func.sum(Transaction.credit_zar)).filter(
        Transaction.account == account_code,
        Transaction.credit_zar > 0,
        Transaction.timestamp >= today_start
    ).scalar() or 0
    
    today_expenses = db.query(func.sum(Transaction.debit_zar)).filter(
        Transaction.account == account_code,
        Transaction.debit_zar > 0,
        Transaction.timestamp >= today_start
    ).scalar() or 0
    
    # Week's transactions
    week_income = db.query(func.sum(Transaction.credit_zar)).filter(
        Transaction.account == account_code,
        Transaction.credit_zar > 0,
        Transaction.timestamp >= week_start
    ).scalar() or 0
    
    week_expenses = db.query(func.sum(Transaction.debit_zar)).filter(
        Transaction.account == account_code,
        Transaction.debit_zar > 0,
        Transaction.timestamp >= week_start
    ).scalar() or 0
    
    # Month's transactions
    month_income = db.query(func.sum(Transaction.credit_zar)).filter(
        Transaction.account == account_code,
        Transaction.credit_zar > 0,
        Transaction.timestamp >= month_start
    ).scalar() or 0
    
    month_expenses = db.query(func.sum(Transaction.debit_zar)).filter(
        Transaction.account == account_code,
        Transaction.debit_zar > 0,
        Transaction.timestamp >= month_start
    ).scalar() or 0
    
    # Recent transactions count
    recent_transactions_count = db.query(Transaction).filter(
        Transaction.account == account_code,
        Transaction.timestamp >= week_start
    ).count()
    
    return DashboardStats(
        current_balance=float(current_balance),
        total_alerts=total_alerts,
        unread_alerts=unread_alerts,
        critical_alerts=critical_alerts,
        today_income=float(today_income),
        today_expenses=float(today_expenses),
        week_income=float(week_income),
        week_expenses=float(week_expenses),
        month_income=float(month_income),
        month_expenses=float(month_expenses),
        recent_transactions_count=recent_transactions_count
    )


@router.get("/analytics/cash-flow/{business_unit_id}", tags=["Analytics"])
def get_cash_flow_trend(
    business_unit_id: str,
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_database)
):
    """Get cash flow trend data for charts."""
    account_code = get_account_code(business_unit_id)
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    
    transactions = db.query(Transaction).filter(
        Transaction.account == account_code,
        Transaction.timestamp >= cutoff_date
    ).order_by(Transaction.timestamp).all()
    
    # Group by day
    daily_data = {}
    for transaction in transactions:
        date_key = transaction.timestamp.date().isoformat()
        if date_key not in daily_data:
            daily_data[date_key] = {
                'date': date_key,
                'income': 0,
                'expenses': 0,
                'balance': transaction.balance_zar or 0
            }
        
        # Use credit_zar for income, debit_zar for expenses
        daily_data[date_key]['income'] += transaction.credit_zar
        daily_data[date_key]['expenses'] += transaction.debit_zar
        daily_data[date_key]['balance'] = transaction.balance_zar or 0
    
    # Convert to list and calculate net flow
    trend_data = []
    for date_key in sorted(daily_data.keys()):
        data = daily_data[date_key]
        data['net_flow'] = data['income'] - data['expenses']
        trend_data.append(data)
    
    return {
        'business_unit_id': business_unit_id,
        'period_days': days,
        'data': trend_data
    }


@router.get("/analytics/category-breakdown/{business_unit_id}", tags=["Analytics"])
def get_category_breakdown(
    business_unit_id: str,
    transaction_type: str = Query('expense', pattern="^(income|expense)$"),
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_database)
):
    """Get spending/income breakdown by category."""
    account_code = get_account_code(business_unit_id)
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    
    # Choose appropriate column based on transaction type
    amount_column = Transaction.debit_zar if transaction_type == 'expense' else Transaction.credit_zar
    
    results = db.query(
        Transaction.category,
        func.sum(amount_column).label('total'),
        func.count(Transaction.id).label('count')
    ).filter(
        Transaction.account == account_code,
        amount_column > 0,
        Transaction.timestamp >= cutoff_date
    ).group_by(Transaction.category).order_by(desc('total')).all()
    
    total_amount = sum(r.total for r in results)
    
    breakdown = [{
        'category': r.category,
        'total': float(r.total),
        'count': r.count,
        'percentage': round((r.total / total_amount * 100) if total_amount > 0 else 0, 2)
    } for r in results]
    
    return {
        'business_unit_id': business_unit_id,
        'transaction_type': transaction_type,
        'period_days': days,
        'total_amount': float(total_amount),
        'breakdown': breakdown
    }


@router.get("/analytics/recent-alerts/{business_unit_id}", tags=["Analytics"])
def get_recent_alerts(
    business_unit_id: str,
    limit: int = Query(10, le=50),
    db: Session = Depends(get_database)
):
    """Get recent alerts for a business unit."""
    alerts = db.query(Alert).filter(
        Alert.business_unit_id == business_unit_id
    ).order_by(desc(Alert.detected_at)).limit(limit).all()
    
    return {
        'business_unit_id': business_unit_id,
        'count': len(alerts),
        'alerts': [AlertResponse.from_orm(alert) for alert in alerts]
    }


@router.get("/business-units", tags=["Analytics"])
def get_business_units(db: Session = Depends(get_database)):
    """Get list of all business units with transaction data."""
    from app.models.business_unit import BusinessUnit
    
    # Get all business units from the business_units table
    units_data = db.query(BusinessUnit).all()
    
    units = []
    for unit in units_data:
        # Get transaction count for this unit
        transaction_count = db.query(Transaction).filter(
            Transaction.account == unit.account_code
        ).count()
        
        # Get last transaction
        last_txn = db.query(Transaction).filter(
            Transaction.account == unit.account_code
        ).order_by(desc(Transaction.timestamp)).first()
        
        units.append({
            'unit_id': unit.unit_id,
            'name': unit.name,
            'last_transaction': last_txn.timestamp.isoformat() if last_txn else None,
            'transaction_count': transaction_count
        })
    
    return {'count': len(units), 'business_units': units}
