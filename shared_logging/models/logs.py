from datetime import datetime
from beanie import Document
from pydantic import Field
from typing import Optional, Dict, Any

class Log(Document):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    event_type: str
    message: str
    user_id: Optional[int] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)
    source: str = "api"

    class Settings:
        name = "logs"
