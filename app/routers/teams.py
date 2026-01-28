from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from typing import Annotated

from app.database import get_session
from app.models import Team
from app.schemas import TeamCreate, TeamPublic

router = APIRouter(prefix="/teams", tags=["Teams"])

SessionDep = Annotated[Session, Depends(get_session)]


@router.post("/", response_model=TeamPublic)
def create_team(team: TeamCreate, session: SessionDep):
    db_team = Team.model_validate(team)
    session.add(db_team)
    session.commit()
    session.refresh(db_team)
    return db_team


@router.get("/{team_id}", response_model=TeamPublic)
def get_team(team_id: int, session: SessionDep):
    team = session.get(Team, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return team


@router.delete("/{team_id}")
def delete_team(team_id: int, session: SessionDep):
    team = session.get(Team, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    for hero in team.heroes:
        hero.team_id = None
        hero.team = None
        session.add(hero)

    session.delete(team)
    session.commit()
    return {"ok": True}
