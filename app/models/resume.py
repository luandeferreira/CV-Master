
from pydantic import BaseModel
from typing import Optional
from enum import Enum

class StrategyEnum(str, Enum):
    HONEST = "honest"
    STRATEGIC_UPSKILLING = "strategic-upskilling"

class ResumeGenerationRequest(BaseModel):
    user_id: str
    job_description: str
    user_api_key: Optional[str] = None
    strategy: StrategyEnum = StrategyEnum.HONEST
    save_to_drive: bool = False
