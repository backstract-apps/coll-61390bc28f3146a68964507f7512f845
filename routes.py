from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/players/')
async def get_players(db: Session = Depends(get_db)):
    try:
        return await service.get_players(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/players/player_id')
async def get_players_player_id(player_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_players_player_id(db, player_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/teams/')
async def post_teams(raw_data: schemas.PostTeams, db: Session = Depends(get_db)):
    try:
        return await service.post_teams(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/players/')
async def post_players(raw_data: schemas.PostPlayers, db: Session = Depends(get_db)):
    try:
        return await service.post_players(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/players/player_id/')
async def put_players_player_id(raw_data: schemas.PutPlayersPlayerId, db: Session = Depends(get_db)):
    try:
        return await service.put_players_player_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/players/player_id')
async def delete_players_player_id(player_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_players_player_id(db, player_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/teams/')
async def get_teams(db: Session = Depends(get_db)):
    try:
        return await service.get_teams(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/teams/team_id')
async def get_teams_team_id(team_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_teams_team_id(db, team_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/teams/team_id/')
async def put_teams_team_id(raw_data: schemas.PutTeamsTeamId, db: Session = Depends(get_db)):
    try:
        return await service.put_teams_team_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/teams/team_id')
async def delete_teams_team_id(team_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_teams_team_id(db, team_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/matches/')
async def get_matches(db: Session = Depends(get_db)):
    try:
        return await service.get_matches(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/matches/match_id')
async def get_matches_match_id(match_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_matches_match_id(db, match_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/matches/')
async def post_matches(raw_data: schemas.PostMatches, db: Session = Depends(get_db)):
    try:
        return await service.post_matches(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/matches/match_id/')
async def put_matches_match_id(raw_data: schemas.PutMatchesMatchId, db: Session = Depends(get_db)):
    try:
        return await service.put_matches_match_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/matches/match_id')
async def delete_matches_match_id(match_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_matches_match_id(db, match_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

