
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from app.models.user import UserProfile
from app.models.resume import ResumeGenerationRequest
from app.services import ai_service, pdf_service, gdrive_service
from typing import Dict

router = APIRouter()

# Mock database
db: Dict[str, UserProfile] = {}

@router.post("/profile/{user_id}")
def create_or_update_profile(user_id: str, profile: UserProfile):
    """Creates or updates a user's Master Profile."""
    db[user_id] = profile
    return {"message": f"Profile for user {user_id} created/updated successfully."}

@router.get("/profile/{user_id}", response_model=UserProfile)
def get_profile(user_id: str):
    """Retrieves a user's Master Profile."""
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return db[user_id]

@router.post("/resume/generate")
async def generate_resume(request: ResumeGenerationRequest):
    """Generates a customized resume."""
    if request.user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")

    user_profile = db[request.user_id]

    # 1. Call AI service
    ai_resume_data = await ai_service.get_ai_customized_resume(
        user_profile=user_profile,
        job_description=request.job_description,
        user_api_key=request.user_api_key
    )

    # 2. Call PDF service
    pdf_content = pdf_service.generate_pdf(ai_resume_data)

    # 3. (Optional) Call Google Drive service
    if request.save_to_drive:
        # In a real app, you would get the job title and company from the job description
        gdrive_service.save_to_google_drive(pdf_content, "Software Engineer", "Tech Company")

    # 4. Return the PDF
    return StreamingResponse(pdf_content, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=resume.pdf"})
