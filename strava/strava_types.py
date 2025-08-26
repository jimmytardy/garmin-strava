from typing import TypedDict, Optional

class StravaActivity(TypedDict):
    id: int
    name: str
    type: str
    device_name: Optional[str]
    external_id: Optional[str]
