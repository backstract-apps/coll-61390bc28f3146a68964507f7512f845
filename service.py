from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_players(db: Session):

    query = db.query(models.Players)

    players_all = query.all()
    players_all = (
        [new_data.to_dict() for new_data in players_all] if players_all else players_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_all": players_all},
    }
    return res


async def get_players_player_id(db: Session, player_id: int):

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.player_id == player_id))

    players_one = query.first()

    players_one = (
        (
            players_one.to_dict()
            if hasattr(players_one, "to_dict")
            else vars(players_one)
        )
        if players_one
        else players_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_one": players_one},
    }
    return res


async def post_teams(db: Session, raw_data: schemas.PostTeams):
    name: str = raw_data.name
    colors: str = raw_data.colors

    record_to_be_added = {"name": name, "colors": colors}
    new_teams = models.Teams(**record_to_be_added)
    db.add(new_teams)
    db.commit()
    db.refresh(new_teams)
    teams_inserted_record = new_teams.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_inserted_record": teams_inserted_record},
    }
    return res


async def post_players(db: Session, raw_data: schemas.PostPlayers):
    name: str = raw_data.name
    skills: str = raw_data.skills
    position: str = raw_data.position
    team_id: int = raw_data.team_id

    record_to_be_added = {
        "name": name,
        "skills": skills,
        "team_id": team_id,
        "position": position,
    }
    new_players = models.Players(**record_to_be_added)
    db.add(new_players)
    db.commit()
    db.refresh(new_players)
    players_inserted_record = new_players.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_inserted_record": players_inserted_record},
    }
    return res


async def put_players_player_id(db: Session, raw_data: schemas.PutPlayersPlayerId):
    player_id: int = raw_data.player_id
    name: str = raw_data.name
    skills: str = raw_data.skills
    position: str = raw_data.position
    team_id: int = raw_data.team_id

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.player_id == player_id))
    players_edited_record = query.first()

    if players_edited_record:
        for key, value in {
            "name": name,
            "skills": skills,
            "team_id": team_id,
            "position": position,
            "player_id": player_id,
        }.items():
            setattr(players_edited_record, key, value)

        db.commit()
        db.refresh(players_edited_record)

        players_edited_record = (
            players_edited_record.to_dict()
            if hasattr(players_edited_record, "to_dict")
            else vars(players_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_edited_record": players_edited_record},
    }
    return res


async def delete_players_player_id(db: Session, player_id: int):

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.player_id == player_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        players_deleted = record_to_delete.to_dict()
    else:
        players_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_deleted": players_deleted},
    }
    return res


async def get_teams(db: Session):

    query = db.query(models.Teams)

    teams_all = query.all()
    teams_all = (
        [new_data.to_dict() for new_data in teams_all] if teams_all else teams_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_all": teams_all},
    }
    return res


async def get_teams_team_id(db: Session, team_id: int):

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.team_id == team_id))

    teams_one = query.first()

    teams_one = (
        (teams_one.to_dict() if hasattr(teams_one, "to_dict") else vars(teams_one))
        if teams_one
        else teams_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_one": teams_one},
    }
    return res


async def put_teams_team_id(db: Session, raw_data: schemas.PutTeamsTeamId):
    team_id: int = raw_data.team_id
    name: str = raw_data.name
    colors: str = raw_data.colors

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.team_id == team_id))
    teams_edited_record = query.first()

    if teams_edited_record:
        for key, value in {"name": name, "colors": colors, "team_id": team_id}.items():
            setattr(teams_edited_record, key, value)

        db.commit()
        db.refresh(teams_edited_record)

        teams_edited_record = (
            teams_edited_record.to_dict()
            if hasattr(teams_edited_record, "to_dict")
            else vars(teams_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_edited_record": teams_edited_record},
    }
    return res


async def delete_teams_team_id(db: Session, team_id: int):

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.team_id == team_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teams_deleted = record_to_delete.to_dict()
    else:
        teams_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_deleted": teams_deleted},
    }
    return res


async def get_matches(db: Session):

    query = db.query(models.Matches)

    matches_all = query.all()
    matches_all = (
        [new_data.to_dict() for new_data in matches_all] if matches_all else matches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_all": matches_all},
    }
    return res


async def get_matches_match_id(db: Session, match_id: int):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.match_id == match_id))

    matches_one = query.first()

    matches_one = (
        (
            matches_one.to_dict()
            if hasattr(matches_one, "to_dict")
            else vars(matches_one)
        )
        if matches_one
        else matches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_one": matches_one},
    }
    return res


async def post_matches(db: Session, raw_data: schemas.PostMatches):
    home_team_id: int = raw_data.home_team_id
    away_team_id: int = raw_data.away_team_id
    score: str = raw_data.score
    game_date: str = raw_data.game_date

    record_to_be_added = {
        "score": score,
        "game_date": game_date,
        "away_team_id": away_team_id,
        "home_team_id": home_team_id,
    }
    new_matches = models.Matches(**record_to_be_added)
    db.add(new_matches)
    db.commit()
    db.refresh(new_matches)
    matches_inserted_record = new_matches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_inserted_record": matches_inserted_record},
    }
    return res


async def put_matches_match_id(db: Session, raw_data: schemas.PutMatchesMatchId):
    match_id: int = raw_data.match_id
    home_team_id: int = raw_data.home_team_id
    away_team_id: int = raw_data.away_team_id
    score: str = raw_data.score
    game_date: str = raw_data.game_date

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.match_id == match_id))
    matches_edited_record = query.first()

    if matches_edited_record:
        for key, value in {
            "score": score,
            "match_id": match_id,
            "game_date": game_date,
            "away_team_id": away_team_id,
            "home_team_id": home_team_id,
        }.items():
            setattr(matches_edited_record, key, value)

        db.commit()
        db.refresh(matches_edited_record)

        matches_edited_record = (
            matches_edited_record.to_dict()
            if hasattr(matches_edited_record, "to_dict")
            else vars(matches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_edited_record": matches_edited_record},
    }
    return res


async def delete_matches_match_id(db: Session, match_id: int):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.match_id == match_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        matches_deleted = record_to_delete.to_dict()
    else:
        matches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_deleted": matches_deleted},
    }
    return res
