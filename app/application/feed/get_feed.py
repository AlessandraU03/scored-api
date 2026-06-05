from typing import List
from app.domain.entities.activity import Activity
from app.domain.ports.activity_repository import IActivityRepository


class GetFeedUseCase:
    def __init__(self, repo: IActivityRepository):
        self.repo = repo

    def execute(self, limit: int = 30, offset: int = 0) -> List[Activity]:
        return self.repo.find_global_feed(limit=limit, offset=offset)
