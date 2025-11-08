# from sqlalchemy.orm import Session
# from sqlalchemy import and_, or_
# from typing import List, Optional
# # from app.models.money_mule import MoneyMuleCase
# # from app.schemas.money_mule import MoneyMuleCaseCreate, MoneyMuleCaseUpdate

# class MoneyMuleRepository:
#     def __init__(self, db: Session):
#         self.db = db

#     def get_all(self, skip: int = 0, limit: Optional[int] = None) -> List[MoneyMuleCase]:
#         query = self.db.query(MoneyMuleCase)
        
#         query = query.order_by(MoneyMuleCase.id)
        
#         if limit is not None:
#             return query.offset(skip).limit(limit).all()
#         else:
#             return query.all()

#     def get_by_id(self, case_id: int) -> Optional[MoneyMuleCase]:
#         return self.db.query(MoneyMuleCase).filter(MoneyMuleCase.id == case_id).first()

#     def get_by_workflow_number(self, workflow_case_number: str) -> Optional[MoneyMuleCase]:
#         return self.db.query(MoneyMuleCase).filter(MoneyMuleCase.workflow_case_number == workflow_case_number).first()

#     def create(self, case_data: MoneyMuleCaseCreate) -> MoneyMuleCase:
#         db_case = MoneyMuleCase(**case_data.dict())
#         self.db.add(db_case)
#         self.db.commit()
#         self.db.refresh(db_case)
#         return db_case

#     def update(self, case_id: int, case_data: MoneyMuleCaseUpdate) -> Optional[MoneyMuleCase]:
#         db_case = self.get_by_id(case_id)
#         if not db_case:
#             return None
        
#         update_data = case_data.dict(exclude_unset=True)
#         for field, value in update_data.items():
#             setattr(db_case, field, value)
        
#         self.db.commit()
#         self.db.refresh(db_case)
#         return db_case

#     def delete(self, case_id: int) -> bool:
#         db_case = self.get_by_id(case_id)
#         if not db_case:
#             return False
        
#         self.db.delete(db_case)
#         self.db.commit()
#         return True

#     def count_total(self) -> int:
#         return self.db.query(MoneyMuleCase).count()

#     def count_by_outcome(self, outcome: Optional[str] = None) -> int:
#         query = self.db.query(MoneyMuleCase)
#         if outcome is None:
#             query = query.filter(MoneyMuleCase.investigation_outcome.is_(None))
#         else:
#             query = query.filter(MoneyMuleCase.investigation_outcome == outcome)
#         return query.count()