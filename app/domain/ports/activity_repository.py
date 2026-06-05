from abc import ABC, abstractmethod
from typing import List
from app.domain.entities.activity import Activity


class IActivityRepository(ABC):
    @abstractmethod
    def save(self, activity: Activity) -> Activity: ...
    @abstractmethod
    def find_global_feed(self, limit: int = 30, offset: int = 0) -> List[Activity]: ...
    @abstractmethod
    def find_by_user(self, user_id: int) -> List[Activity]: ...
