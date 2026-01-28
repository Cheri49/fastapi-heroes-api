from sqlmodel import SQLModel


# HEROES

class HeroBase(SQLModel):
    name: str
    age: int | None = None


class HeroCreate(HeroBase):
    secret_name: str
    team_id: int | None = None


class HeroUpdate(SQLModel):
    name: str | None = None
    age: int | None = None
    secret_name: str | None = None
    team_id: int | None = None


class HeroPublic(HeroBase):
    id: int
    team_id: int | None = None


# TEAMS

class TeamBase(SQLModel):
    name: str
    headquarters: str | None = None


class TeamCreate(TeamBase):
    pass


class TeamUpdate(SQLModel):
    name: str | None = None
    headquarters: str | None = None


class TeamPublic(TeamBase):
    id: int
