from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Players(BaseModel):
    name: Optional[str]=None
    skills: Optional[str]=None
    position: Optional[str]=None
    team_id: Optional[int]=None


class ReadPlayers(BaseModel):
    name: Optional[str]=None
    skills: Optional[str]=None
    position: Optional[str]=None
    team_id: Optional[int]=None
    class Config:
        from_attributes = True


class Teams(BaseModel):
    name: Optional[str]=None
    colors: Optional[str]=None


class ReadTeams(BaseModel):
    name: Optional[str]=None
    colors: Optional[str]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    home_team_id: Optional[int]=None
    away_team_id: Optional[int]=None
    score: Optional[str]=None
    game_date: Optional[Any]=None


class ReadMatches(BaseModel):
    home_team_id: Optional[int]=None
    away_team_id: Optional[int]=None
    score: Optional[str]=None
    game_date: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTeams(BaseModel):
    name: Optional[str]=None
    colors: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayers(BaseModel):
    name: Optional[str]=None
    skills: Optional[str]=None
    position: Optional[str]=None
    team_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutPlayersPlayerId(BaseModel):
    player_id: Optional[int]=None
    name: Optional[str]=None
    skills: Optional[str]=None
    position: Optional[str]=None
    team_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutTeamsTeamId(BaseModel):
    team_id: Optional[int]=None
    name: Optional[str]=None
    colors: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    home_team_id: Optional[int]=None
    away_team_id: Optional[int]=None
    score: Optional[str]=None
    game_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesMatchId(BaseModel):
    match_id: Optional[int]=None
    home_team_id: Optional[int]=None
    away_team_id: Optional[int]=None
    score: Optional[str]=None
    game_date: Optional[str]=None

    class Config:
        from_attributes = True

