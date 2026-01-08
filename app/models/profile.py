
from sqlmodel import SQLModel, Field
from typing import Optional

class GitHubProfile(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str
    name: str
    public_repos: int
