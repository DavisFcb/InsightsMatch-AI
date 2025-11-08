import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
from sqlalchemy.orm import Session
from app.models.transaction import Transaction, Alert
from app.schemas.transaction import AlertCreate
from app.core.config import settings
import json


class AnomalyDetectionService:
    """
    AI-powered anomaly detection service using statistical analysis.
    Detects cash flow dips, large transactions, threshold breaches, and spending anomalies.
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.anomaly_threshold = settings.ANOMALY_THRESHOLD
        self.large_transaction_threshold = settings.LARGE_TRANSACTION_THRESHOLD
        self.cash_flow_dip_threshold = settings.CASH_FLOW_DIP_THRESHOLD
    
    def analyze_transaction(self, transaction: Transaction) -> List[Alert]:
        """
        Analyze a single transaction for anomalies and generate alerts.
        Returns list of alerts if anomalies detected.
        """
        alerts = []
        
        # Get historical transactions for the business
        historical_transactions = self._get_historical_transactions(
            transaction.business_id,
            days=30
        )
        
        if not historical_transactions:
            # Not enough historical data
            return alerts
        
        # Convert to DataFrame for analysis
        df = self._transactions_to_dataframe(historical_transactions)
        
        # 1. Check for large transaction
        if transaction.amount >= self.large_transaction_threshold:
            alert = self._create_large_transaction_alert(transaction)
            alerts.append(alert)
        
        # 2. Check for statistical anomaly
        anomaly_alert = self._detect_statistical_anomaly(transaction, df)
        if anomaly_alert:
            alerts.append(anomaly_alert)
        
        # 3. Check for cash flow dip
        cash_flow_alert = self._detect_cash_flow_dip(transaction, df)
        if cash_flow_alert:
            alerts.append(cash_flow_alert)
        
        # 4. Check for unusual category spending
        category_alert = self._detect_category_anomaly(transaction, df)
        if category_alert:
            alerts.append(category_alert)
        
        # Save alerts to database
        for alert in alerts:
            self._save_alert(alert)
        
        return alerts
    
    def _get_historical_transactions(self, business_id: str, days: int = 30) -> List[Transaction]:
        """Get historical transactions for analysis."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        return self.db.query(Transaction).filter(
            Transaction.business_id == business_id,
            Transaction.timestamp >= cutoff_date
        ).order_by(Transaction.timestamp.desc()).all()
    
    def _transactions_to_dataframe(self, transactions: List[Transaction]) -> pd.DataFrame:
        """Convert transactions to pandas DataFrame for analysis."""
        data = [{
            'id': t.id,
            'amount': t.amount,
            'transaction_type': t.transaction_type,
            'category': t.category,
            'timestamp': t.timestamp,
            'account_balance': t.account_balance
        } for t in transactions]
        return pd.DataFrame(data)
    
    def _create_large_transaction_alert(self, transaction: Transaction) -> Alert:
        """Create alert for large transaction."""
        recommended_action = self._get_large_transaction_recommendation(transaction)
        
        return Alert(
            business_id=transaction.business_id,
            business_name=transaction.business_name,
            alert_type='large_transaction',
            severity='high',
            title=f'Large {transaction.transaction_type.capitalize()} Detected',
            description=f'A large {transaction.transaction_type} of ${transaction.amount:,.2f} was detected in category "{transaction.category}".',
            recommended_action=recommended_action,
            transaction_id=transaction.id,
            amount=transaction.amount,
            metadata_json=json.dumps({
                'category': transaction.category,
                'merchant': transaction.merchant,
                'threshold': self.large_transaction_threshold
            })
        )
    
    def _detect_statistical_anomaly(self, transaction: Transaction, df: pd.DataFrame) -> Optional[Alert]:
        """Detect statistical anomalies using z-score."""
        # Filter by transaction type
        same_type = df[df['transaction_type'] == transaction.transaction_type]
        
        if len(same_type) < 5:  # Need minimum data
            return None
        
        mean_amount = same_type['amount'].mean()
        std_amount = same_type['amount'].std()
        
        if std_amount == 0:
            return None
        
        z_score = abs((transaction.amount - mean_amount) / std_amount)
        
        if z_score > self.anomaly_threshold:
            severity = 'critical' if z_score > 4 else 'high' if z_score > 3 else 'medium'
            
            return Alert(
                business_id=transaction.business_id,
                business_name=transaction.business_name,
                alert_type='anomaly',
                severity=severity,
                title=f'Unusual Transaction Pattern Detected',
                description=f'Transaction of ${transaction.amount:,.2f} is {z_score:.1f} standard deviations from normal. Average {transaction.transaction_type} is ${mean_amount:,.2f}.',
                recommended_action='Review this transaction for potential errors or fraud. Consider setting up approval workflows for similar amounts.',
                transaction_id=transaction.id,
                amount=transaction.amount,
                metadata_json=json.dumps({
                    'z_score': float(z_score),
                    'mean_amount': float(mean_amount),
                    'std_amount': float(std_amount)
                })
            )
        
        return None
    
    def _detect_cash_flow_dip(self, transaction: Transaction, df: pd.DataFrame) -> Optional[Alert]:
        """Detect significant cash flow dips."""
        if transaction.account_balance is None:
            return None
        
        # Get recent balance history
        recent_balances = df[df['account_balance'].notna()]['account_balance'].head(10)
        
        if len(recent_balances) < 3:
            return None
        
        avg_balance = recent_balances.mean()
        
        # Check if current balance is significantly lower
        if avg_balance > 0:
            dip_percentage = (avg_balance - transaction.account_balance) / avg_balance
            
            if dip_percentage > self.cash_flow_dip_threshold:
                severity = 'critical' if dip_percentage > 0.5 else 'high'
                
                return Alert(
                    business_id=transaction.business_id,
                    business_name=transaction.business_name,
                    alert_type='cash_flow_dip',
                    severity=severity,
                    title='Significant Cash Flow Dip Detected',
                    description=f'Account balance has dropped {dip_percentage*100:.1f}% from recent average. Current: ${transaction.account_balance:,.2f}, Average: ${avg_balance:,.2f}.',
                    recommended_action=self._get_cash_flow_recommendation(dip_percentage),
                    transaction_id=transaction.id,
                    amount=transaction.account_balance,
                    metadata_json=json.dumps({
                        'dip_percentage': float(dip_percentage),
                        'avg_balance': float(avg_balance),
                        'current_balance': float(transaction.account_balance)
                    })
                )
        
        return None
    
    def _detect_category_anomaly(self, transaction: Transaction, df: pd.DataFrame) -> Optional[Alert]:
        """Detect unusual spending in specific category."""
        # Get transactions in same category
        same_category = df[
            (df['category'] == transaction.category) & 
            (df['transaction_type'] == transaction.transaction_type)
        ]
        
        if len(same_category) < 3:
            return None
        
        avg_category_amount = same_category['amount'].mean()
        
        # Check if this transaction is significantly higher than category average
        if transaction.amount > avg_category_amount * 2.5:
            return Alert(
                business_id=transaction.business_id,
                business_name=transaction.business_name,
                alert_type='threshold_breach',
                severity='medium',
                title=f'Unusual {transaction.category} Spending',
                description=f'{transaction.transaction_type.capitalize()} of ${transaction.amount:,.2f} in "{transaction.category}" is significantly higher than usual (avg: ${avg_category_amount:,.2f}).',
                recommended_action=f'Review {transaction.category} budget allocation. Consider setting spending limits for this category.',
                transaction_id=transaction.id,
                amount=transaction.amount,
                metadata_json=json.dumps({
                    'category': transaction.category,
                    'avg_category_amount': float(avg_category_amount),
                    'multiplier': float(transaction.amount / avg_category_amount)
                })
            )
        
        return None
    
    def _get_large_transaction_recommendation(self, transaction: Transaction) -> str:
        """Get contextual recommendation for large transaction."""
        if transaction.transaction_type == 'expense':
            return 'Consider: 1) Review vendor contract terms, 2) Explore payment plan options, 3) Check if purchase aligns with budget goals.'
        else:  # income
            return 'Consider: 1) Allocate funds strategically, 2) Review investment opportunities, 3) Build emergency fund reserves.'
    
    def _get_cash_flow_recommendation(self, dip_percentage: float) -> str:
        """Get contextual recommendation for cash flow dip."""
        if dip_percentage > 0.5:
            return 'URGENT: 1) Review available credit lines, 2) Contact your bank for emergency funding options, 3) Defer non-essential payments, 4) Consider invoice factoring.'
        else:
            return 'Consider: 1) Review upcoming receivables, 2) Explore short-term financing options, 3) Optimize payment terms with suppliers, 4) Consider fund sweep from reserves.'
    
    def _save_alert(self, alert: Alert):
        """Save alert to database."""
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        return alert
    
    def get_analytics_summary(self, business_id: str, days: int = 7) -> Dict:
        """Get analytics summary for dashboard."""
        transactions = self._get_historical_transactions(business_id, days)
        
        if not transactions:
            return {
                'total_transactions': 0,
                'total_income': 0,
                'total_expenses': 0,
                'net_cash_flow': 0,
                'avg_transaction_size': 0,
                'anomaly_count': 0
            }
        
        df = self._transactions_to_dataframe(transactions)
        
        income_df = df[df['transaction_type'] == 'income']
        expense_df = df[df['transaction_type'] == 'expense']
        
        total_income = income_df['amount'].sum() if len(income_df) > 0 else 0
        total_expenses = expense_df['amount'].sum() if len(expense_df) > 0 else 0
        
        # Count recent alerts
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        alert_count = self.db.query(Alert).filter(
            Alert.business_id == business_id,
            Alert.detected_at >= cutoff_date
        ).count()
        
        return {
            'total_transactions': len(df),
            'total_income': float(total_income),
            'total_expenses': float(total_expenses),
            'net_cash_flow': float(total_income - total_expenses),
            'avg_transaction_size': float(df['amount'].mean()),
            'anomaly_count': alert_count
        }
