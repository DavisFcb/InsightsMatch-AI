"""
Opportunity Detection Engine
Analyzes transaction patterns to generate AI-detected business opportunities.
"""

from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.models.opportunity import Opportunity
from datetime import datetime, timedelta
import json


class OpportunityEngine:
    """
    Detects business opportunities from transaction patterns.
    Generates Tinder-style cards for businesses to swipe on.
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def generate_all_opportunities(self):
        """Generate all opportunity types based on current transaction data."""
        opportunities = []
        
        # Detect different opportunity types
        opportunities.extend(self._detect_forex_opportunities())
        opportunities.extend(self._detect_payment_optimization())
        opportunities.extend(self._detect_supplier_diversification())
        opportunities.extend(self._detect_working_capital_gaps())
        
        # Save to database
        for opp in opportunities:
            # Check if similar opportunity already exists
            existing = self.db.query(Opportunity).filter(
                Opportunity.opportunity_type == opp.opportunity_type,
                Opportunity.is_active == True
            ).first()
            
            if not existing:
                self.db.add(opp)
        
        self.db.commit()
        return opportunities
    
    def _detect_forex_opportunities(self):
        """Detect forex hedging opportunities from GBP exposure."""
        opportunities = []
        
        # Get all HQ transactions (GBP) - using account='HO'
        hq_transactions = self.db.query(Transaction).filter(
            Transaction.account == "HO",
            Transaction.currency == "GBP"
        ).all()
        
        if not hq_transactions:
            return opportunities
        
        # Calculate total GBP exposure (debits)
        total_gbp_exposure = sum(t.debit_fc for t in hq_transactions if t.debit_fc > 0)
        
        # Convert to ZAR for potential value (approximate rate: 1 GBP = 23 ZAR)
        gbp_to_zar_rate = 23.0
        zar_exposure = total_gbp_exposure * gbp_to_zar_rate
        
        # Calculate potential savings from hedging (assume 2-5% volatility protection)
        potential_savings = zar_exposure * 0.03  # 3% average
        
        data_points = [
            f"Total GBP imports: £{total_gbp_exposure:,.2f}",
            f"ZAR equivalent: R{zar_exposure:,.2f}",
            f"Number of import transactions: {len(hq_transactions)}",
            f"Average transaction: £{total_gbp_exposure/len(hq_transactions):,.2f}",
            "Main suppliers: UK Apparel Ltd, Leeds Denim"
        ]
        
        opp = Opportunity(
            opportunity_type="forex_hedging",
            title="Protect Against GBP/ZAR Volatility",
            description=f"Your business has £{total_gbp_exposure:,.2f} in UK import exposure. Currency fluctuations could significantly impact your margins.",
            potential_value=potential_savings,
            priority="high",
            insight_summary=f"You're exposed to R{zar_exposure:,.2f} in forex risk. A 5% GBP spike could cost R{zar_exposure * 0.05:,.2f}.",
            recommended_action="Consider a forward exchange contract to lock in rates for next 6-12 months. We can introduce you to our FX desk.",
            data_points=json.dumps(data_points),
            is_active=True,
            created_at=datetime.utcnow()
        )
        
        opportunities.append(opp)
        return opportunities
    
    def _detect_payment_optimization(self):
        """Detect payment processor optimization from multiple processors."""
        opportunities = []
        
        # Get all JHB transactions grouped by payment processor (account='JHB01')
        jhb_transactions = self.db.query(Transaction).filter(
            Transaction.account == "JHB01",
            Transaction.credit_zar > 0  # Income transactions have credit
        ).all()
        
        if not jhb_transactions:
            return opportunities
        
        # Count unique payment processors
        processors = {}
        for t in jhb_transactions:
            processor = t.counterparty
            if processor not in processors:
                processors[processor] = {"count": 0, "total": 0}
            processors[processor]["count"] += 1
            processors[processor]["total"] += t.credit_zar
        
        if len(processors) < 3:
            return opportunities  # Only flag if using 3+ processors
        
        total_revenue = sum(t.credit_zar for t in jhb_transactions)
        
        # Calculate potential savings from consolidation (assume 0.5% lower fees)
        potential_savings = total_revenue * 0.005
        
        processor_summary = [f"{proc}: {data['count']} transactions, R{data['total']:,.2f}" 
                            for proc, data in processors.items()]
        
        data_points = [
            f"Number of payment processors: {len(processors)}",
            f"Total retail revenue: R{total_revenue:,.2f}",
            *processor_summary,
            "Average transaction fees: ~2.5-3.5% across providers"
        ]
        
        opp = Opportunity(
            opportunity_type="payment_optimization",
            title="Consolidate Payment Processors",
            description=f"You're using {len(processors)} different payment processors. Consolidation could reduce fees and simplify reconciliation.",
            potential_value=potential_savings,
            priority="medium",
            insight_summary=f"Managing {len(processors)} processors adds complexity. Single provider = better rates + easier reporting.",
            recommended_action="Our merchant services team can negotiate bulk rates with a single processor. Potential 0.5-1% fee reduction.",
            data_points=json.dumps(data_points),
            is_active=True,
            created_at=datetime.utcnow()
        )
        
        opportunities.append(opp)
        return opportunities
    
    def _detect_supplier_diversification(self):
        """Detect supplier concentration risk."""
        opportunities = []
        
        # Get all HQ supplier transactions (account='HO')
        hq_suppliers = self.db.query(Transaction).filter(
            Transaction.account == "HO",
            Transaction.debit_fc > 0  # Expense transactions have debit
        ).all()
        
        if not hq_suppliers:
            return opportunities
        
        # Count suppliers
        suppliers = {}
        for t in hq_suppliers:
            supplier = t.counterparty
            if supplier not in suppliers:
                suppliers[supplier] = {"count": 0, "total": 0}
            suppliers[supplier]["count"] += 1
            suppliers[supplier]["total"] += t.debit_fc
        
        if len(suppliers) > 2:
            return opportunities  # Only flag if using 2 or fewer suppliers
        
        total_spend = sum(t.debit_fc for t in hq_suppliers)
        
        # Risk value is total spend (100% concentration)
        risk_value = total_spend * 23.0  # Convert to ZAR
        
        supplier_breakdown = [f"{sup}: £{data['total']:,.2f} ({data['count']} orders)" 
                             for sup, data in suppliers.items()]
        
        data_points = [
            f"Active suppliers: {len(suppliers)}",
            f"Total import spend: £{total_spend:,.2f}",
            *supplier_breakdown,
            "Geographic concentration: 100% UK-based",
            "Supply chain risk: HIGH"
        ]
        
        opp = Opportunity(
            opportunity_type="supplier_diversification",
            title="Diversify Supply Chain Risk",
            description=f"100% of imports from {len(suppliers)} UK suppliers. Single-country dependency creates supply chain vulnerability.",
            potential_value=risk_value,
            priority="high",
            insight_summary="Brexit, shipping disruptions, or supplier issues could halt your entire inventory pipeline.",
            recommended_action="Our trade finance team can help identify alternative suppliers in EU/Asia. Consider dual-sourcing strategy.",
            data_points=json.dumps(data_points),
            is_active=True,
            created_at=datetime.utcnow()
        )
        
        opportunities.append(opp)
        return opportunities
    
    def _detect_working_capital_gaps(self):
        """Detect timing gaps between expenses and income."""
        opportunities = []
        
        # Get HQ expenses and JHB income
        hq_expenses = self.db.query(Transaction).filter(
            Transaction.account == "HO",
            Transaction.debit_fc > 0
        ).all()
        
        jhb_income = self.db.query(Transaction).filter(
            Transaction.account == "JHB01",
            Transaction.credit_zar > 0
        ).all()
        
        if not hq_expenses or not jhb_income:
            return opportunities
        
        # Calculate totals
        total_imports_gbp = sum(t.debit_fc for t in hq_expenses)
        total_sales_zar = sum(t.credit_zar for t in jhb_income)
        
        # Convert GBP to ZAR
        total_imports_zar = total_imports_gbp * 23.0
        
        # Calculate working capital gap
        working_capital_gap = total_imports_zar - total_sales_zar
        
        if working_capital_gap <= 0:
            return opportunities  # No gap to flag
        
        # Potential value: interest saved on bridging finance
        potential_facility_value = working_capital_gap * 0.12  # 12% annual interest
        
        data_points = [
            f"Import costs: R{total_imports_zar:,.2f} (£{total_imports_gbp:,.2f})",
            f"Retail revenue: R{total_sales_zar:,.2f}",
            f"Working capital gap: R{working_capital_gap:,.2f}",
            "Cash flow timing: Imports paid upfront, sales collected over time",
            "Current inventory turnover: Unknown"
        ]
        
        opp = Opportunity(
            opportunity_type="working_capital",
            title="Bridge Your Cash Flow Gap",
            description=f"R{working_capital_gap:,.2f} gap between import payments and retail collections. This ties up significant capital.",
            potential_value=potential_facility_value,
            priority="critical",
            insight_summary="You're funding inventory with working capital. A trade finance facility could free up cash.",
            recommended_action="Explore our inventory financing or supplier payment terms extension. Typical 60-90 day facilities available.",
            data_points=json.dumps(data_points),
            is_active=True,
            created_at=datetime.utcnow()
        )
        
        opportunities.append(opp)
        return opportunities


def generate_opportunities_for_db(db: Session):
    """Helper function to generate opportunities and save to database."""
    engine = OpportunityEngine(db)
    return engine.generate_all_opportunities()
