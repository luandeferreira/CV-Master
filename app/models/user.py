
from pydantic import BaseModel, EmailStr, HttpUrl
from typing import List, Optional

class Education(BaseModel):
    institution: str
    degree: str
    start_date: str
    end_date: str

class Experience(BaseModel):
    company: str
    position: str
    start_date: str
    end_date: str
    description: List[str]

class UserProfile(BaseModel):
    full_name: str
    email: EmailStr
    phone_number: str
    linkedin_url: Optional[HttpUrl]
    github_url: Optional[HttpUrl]
    professional_summary: str
    skills: List[str]
    education: List[Education]
    experience: List[Experience]
