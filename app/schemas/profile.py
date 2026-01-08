
from pydantic import BaseModel

class ProfileCreate(BaseModel):
    username: str

class ProfileRead(BaseModel):
    id: int
    username: str
    name: str
    public_repos: int
