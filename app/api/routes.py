
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from app.db.database import get_session
from app.models.profile import GitHubProfile
from app.schemas.profile import ProfileCreate, ProfileRead
from app.services.github import fetch_github_profile

router = APIRouter()

@router.post("/profiles", response_model=ProfileRead, status_code=status.HTTP_201_CREATED)
async def create_profile(payload: ProfileCreate, session: Session = Depends(get_session)):
    data = await fetch_github_profile(payload.username)
    profile = GitHubProfile(**data)
    session.add(profile)
    session.commit()
    session.refresh(profile)
    return profile

@router.get("/profiles/{profile_id}", response_model=ProfileRead)
def get_profile(profile_id: int, session: Session = Depends(get_session)):
    profile = session.get(GitHubProfile, profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile

@router.put("/profiles/{profile_id}", response_model=ProfileRead)
def update_profile(profile_id: int, session: Session = Depends(get_session)):
    profile = session.get(GitHubProfile, profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    profile.public_repos += 1
    session.add(profile)
    session.commit()
    session.refresh(profile)
    return profile

@router.delete("/profiles/{profile_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_profile(profile_id: int, session: Session = Depends(get_session)):
    profile = session.get(GitHubProfile, profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    session.delete(profile)
    session.commit()
