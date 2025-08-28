from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Dict, Any
from datetime import datetime

class LogCreate(BaseModel):
    event_type: str
    message: str
    user_id: Optional[int]
    metadata: Dict[str, Any]
    source: str

class LogRead(BaseModel):
    id: str = Field(alias="_id")
    timestamp: datetime
    event_type: str
    message: str
    user_id: Optional[int]
    metadata: Dict[str, Any]
    source: str

    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )
