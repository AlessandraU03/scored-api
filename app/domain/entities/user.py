from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class User:
    username: str
    email: str
    hashed_password: str
    id: Optional[int] = None
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)
