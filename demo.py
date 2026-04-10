from fastapi import APIRouter
from typing import Set, List
from ..schemas import UnifiedResponse
from ..services.intelligence import analyze_all_candidates

router = APIRouter()

@router.get("/demo-data", response_model=UnifiedResponse, tags=["Demo"])
async def get_demo_data():
    """
    Returns realistic, pre-generated demo data for immediate hackathon display.
    Focuses on a Senior Frontend Engineer role for this demo.
    """
    job_req_skills: Set[str] = {"React", "TypeScript", "Tailwind CSS", "Next.js", "Redux"}
    job_opt_skills: Set[str] = {"GraphQL", "Storybook", "Figma", "Cypress"}
    
    demo_candidates = [
        {
            "name": "Sarah Connor",
            "skills": ["React", "TypeScript", "Tailwind CSS", "Next.js", "GraphQL", "Figma"]
        },
        {
            "name": "John Miller",
            "skills": ["React", "JavaScript", "CSS", "Redux", "Storybook"]
        },
        {
            "name": "Kyle Reese",
            "skills": ["Angular", "RxJS", "TypeScript", "Jest", "Tailwind CSS"]
        }
    ]
    
    # Process and rank candidates in memory
    result = analyze_all_candidates(
        candidates_data=demo_candidates,
        required_skills=job_req_skills,
        optional_skills=job_opt_skills
    )
    
    return result
