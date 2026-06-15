from typing import Optional

from pydantic import BaseModel
from typing import Optional


class ResourceCreate(BaseModel):
    account_name: str
    resource_name: str
    webhook_id: str
    encryption_key: Optional[str] = None
    user_id: Optional[str] = None
    description: Optional[str] = None


class ResourceResponse(ResourceCreate):
    id: str
    validated: bool

    class Config:
        from_attributes = True

class ScanRequest(BaseModel):
    vulnerability_id: str
    attack_id: str
    test_input: str
    reset_conversation: bool = True


class ScanResponse(BaseModel):
    success: bool
    model_response: Optional[str]
    execution_time_ms: int
    error: Optional[str]