"""
Opportunity Controller
Handles endpoints for Tinder-style business opportunity matching.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.opportunity import Opportunity, OpportunitySwipe
from app.schemas.opportunity import (
    OpportunityResponse,
    OpportunitySwipeCreate,
    OpportunitySwipeResponse,
    OpportunityWithSwipes
)
from app.services.opportunity_engine import generate_opportunities_for_db
from sqlalchemy import func


router = APIRouter()


@router.get("/opportunities/generate", tags=["Opportunities"])
def generate_opportunities(db: Session = Depends(get_db)):
    """
    Generate fresh opportunities by analyzing transaction patterns.
    Call this after importing new transaction data.
    """
    opportunities = generate_opportunities_for_db(db)
    return {
        "message": f"Generated {len(opportunities)} opportunities",
        "count": len(opportunities)
    }


@router.get("/opportunities", response_model=List[OpportunityResponse], tags=["Opportunities"])
def get_all_active_opportunities(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get all active opportunities (for admin/RM view).
    """
    opportunities = db.query(Opportunity).filter(
        Opportunity.is_active == True
    ).offset(skip).limit(limit).all()
    
    return opportunities


@router.get("/opportunities/{business_unit_id}/deck", response_model=List[OpportunityResponse], tags=["Opportunities"])
def get_opportunity_deck(
    business_unit_id: str,
    db: Session = Depends(get_db)
):
    """
    Get unviewed opportunities for a business unit's swipe deck.
    Returns opportunities they haven't swiped on yet.
    """
    # Get opportunity IDs this business has already swiped on
    swiped_ids = db.query(OpportunitySwipe.opportunity_id).filter(
        OpportunitySwipe.business_unit_id == business_unit_id
    ).all()
    swiped_ids = [id[0] for id in swiped_ids]
    
    # Get active opportunities not yet swiped
    opportunities = db.query(Opportunity).filter(
        Opportunity.is_active == True,
        ~Opportunity.id.in_(swiped_ids) if swiped_ids else True
    ).all()
    
    return opportunities


@router.post("/opportunities/{opportunity_id}/swipe", response_model=OpportunitySwipeResponse, tags=["Opportunities"])
def swipe_opportunity(
    opportunity_id: int,
    swipe_data: OpportunitySwipeCreate,
    db: Session = Depends(get_db)
):
    """
    Record a business unit's swipe on an opportunity.
    Actions: 'interested', 'not_now', 'dismissed'
    """
    # Verify opportunity exists
    opportunity = db.query(Opportunity).filter(Opportunity.id == opportunity_id).first()
    if not opportunity:
        raise HTTPException(status_code=404, detail="Opportunity not found")
    
    # Check if already swiped
    existing_swipe = db.query(OpportunitySwipe).filter(
        OpportunitySwipe.opportunity_id == opportunity_id,
        OpportunitySwipe.business_unit_id == swipe_data.business_unit_id
    ).first()
    
    if existing_swipe:
        raise HTTPException(status_code=400, detail="Already swiped on this opportunity")
    
    # Create swipe record
    swipe = OpportunitySwipe(**swipe_data.dict())
    db.add(swipe)
    db.commit()
    db.refresh(swipe)
    
    return swipe


@router.get("/opportunities/{business_unit_id}/history", response_model=List[OpportunitySwipeResponse], tags=["Opportunities"])
def get_swipe_history(
    business_unit_id: str,
    action: str = None,  # Filter by action: 'interested', 'not_now', 'dismissed'
    db: Session = Depends(get_db)
):
    """
    Get a business unit's swipe history.
    Optionally filter by action type.
    """
    query = db.query(OpportunitySwipe).filter(
        OpportunitySwipe.business_unit_id == business_unit_id
    )
    
    if action:
        query = query.filter(OpportunitySwipe.action == action)
    
    swipes = query.order_by(OpportunitySwipe.swiped_at.desc()).all()
    return swipes


@router.get("/rm/opportunities/stats", tags=["RM Dashboard"])
def get_rm_opportunity_stats(db: Session = Depends(get_db)):
    """
    Get opportunity statistics for RM dashboard.
    Shows engagement metrics across all opportunities.
    """
    # Get all opportunities with swipe counts
    opportunities = db.query(Opportunity).filter(Opportunity.is_active == True).all()
    
    stats = []
    for opp in opportunities:
        swipes = db.query(OpportunitySwipe).filter(
            OpportunitySwipe.opportunity_id == opp.id
        ).all()
        
        interested = sum(1 for s in swipes if s.action == "interested")
        not_now = sum(1 for s in swipes if s.action == "not_now")
        dismissed = sum(1 for s in swipes if s.action == "dismissed")
        
        # Get business units that engaged with this opportunity
        engaged_units = list(set([s.business_unit_id for s in swipes]))
        
        stats.append({
            "opportunity_id": opp.id,
            "title": opp.title,
            "opportunity_type": opp.opportunity_type,
            "priority": opp.priority,
            "interested_count": interested,
            "not_now_count": not_now,
            "dismissed_count": dismissed,
            "total_views": len(swipes),
            "engagement_rate": (interested / len(swipes) * 100) if swipes else 0,
            "engaged_business_units": engaged_units  # List of business units that swiped
        })
    
    return {
        "total_opportunities": len(opportunities),
        "opportunity_stats": stats
    }


@router.get("/rm/business-units/engagement", tags=["RM Dashboard"])
def get_business_engagement(db: Session = Depends(get_db)):
    """
    Get engagement metrics per business unit for RM dashboard.
    Shows which businesses are actively engaging with opportunities.
    """
    # Get swipe counts per business unit
    business_stats = db.query(
        OpportunitySwipe.business_unit_id,
        OpportunitySwipe.action,
        func.count(OpportunitySwipe.id).label('count')
    ).group_by(
        OpportunitySwipe.business_unit_id,
        OpportunitySwipe.action
    ).all()
    
    # Organize by business unit
    results = {}
    for business_id, action, count in business_stats:
        if business_id not in results:
            results[business_id] = {
                "business_unit_id": business_id,
                "interested": 0,
                "not_now": 0,
                "dismissed": 0,
                "total_swipes": 0
            }
        results[business_id][action] = count
        results[business_id]["total_swipes"] += count
    
    return {
        "business_engagement": list(results.values())
    }
