from typing import List
from sqlalchemy.orm import Session
from app.domain.entities.activity import Activity
from app.domain.ports.activity_repository import IActivityRepository
from app.infrastructure.db.models import ActivityModel
from app.infrastructure.db.mappers import to_activity


class MySQLActivityRepository(IActivityRepository):
    def __init__(self, db: Session):
        self.db = db

    def save(self, activity: Activity) -> Activity:
        m = ActivityModel(user_id=activity.user_id, title_id=activity.title_id,
                          track_id=activity.track_id, action_type=activity.action_type)
        self.db.add(m); self.db.commit(); self.db.refresh(m)
        return to_activity(m)

    def find_global_feed(self, limit: int = 30, offset: int = 0) -> List[Activity]:
        return [to_activity(m) for m in
                self.db.query(ActivityModel)
                .order_by(ActivityModel.created_at.desc())
                .offset(offset).limit(limit).all()]

    def find_by_user(self, user_id: int) -> List[Activity]:
        return [to_activity(m) for m in
                self.db.query(ActivityModel)
                .filter(ActivityModel.user_id == user_id)
                .order_by(ActivityModel.created_at.desc()).all()]
