"""
Generate business opportunities from transaction data.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.database import SessionLocal
from app.services.opportunity_engine import OpportunityEngine


def main():
    """Generate opportunities."""
    db = SessionLocal()
    
    try:
        print("=== Generating Business Opportunities ===\n")
        
        # Clear existing opportunities
        from app.models.opportunity import Opportunity
        db.query(Opportunity).delete()
        db.commit()
        print("✓ Cleared existing opportunities")
        
        # Generate new opportunities
        engine = OpportunityEngine(db)
        opportunities = engine.generate_all_opportunities()
        
        print(f"\n✅ Generated {len(opportunities)} opportunities:")
        for opp in opportunities:
            print(f"\n  📊 {opp.title}")
            print(f"     Type: {opp.opportunity_type}")
            print(f"     Priority: {opp.priority}")
            print(f"     Value: R{opp.potential_value:,.2f}")
            print(f"     {opp.insight_summary}")
        
    finally:
        db.close()


if __name__ == "__main__":
    main()
