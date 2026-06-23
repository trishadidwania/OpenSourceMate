from fastapi import APIRouter
from pydantic import BaseModel
from ai_repo_summary import generate_repo_summary

router = APIRouter(
    prefix="/repo-summary",
    tags=["Repository Summary AI"]
)


class RepoSummaryRequest(BaseModel):
    repo_name: str
    repo_description: str
    readme_content: str


@router.post("/")
def repo_summary(request: RepoSummaryRequest):
    return generate_repo_summary(
        repo_name=request.repo_name,
        repo_description=request.repo_description,
        readme_content=request.readme_content
    )
