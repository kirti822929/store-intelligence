from pydantic import BaseModel
from typing import Optional


class Event(BaseModel):

    event_id: Optional[str] = None
    store_id: Optional[str] = "STORE_DEMO"

    camera_id: Optional[str] = "CAM_01"

    visitor_id: str

    event_type: str

    zone: str

    dwell_ms: Optional[int] = 0

    is_staff: Optional[bool] = False

    confidence: Optional[float] = 1.0