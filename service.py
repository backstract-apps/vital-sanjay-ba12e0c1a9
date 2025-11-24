from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_table_two(db: Session):

    query = db.query(models.TableTwo)

    table_two_all = query.all()
    table_two_all = (
        [new_data.to_dict() for new_data in table_two_all]
        if table_two_all
        else table_two_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_all": table_two_all},
    }
    return res


async def get_table_three(db: Session):

    query = db.query(models.TableThree)

    table_three_all = query.all()
    table_three_all = (
        [new_data.to_dict() for new_data in table_three_all]
        if table_three_all
        else table_three_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_all": table_three_all},
    }
    return res


async def get_table_one(db: Session):

    query = db.query(models.TableOne)

    table_one_all = query.all()
    table_one_all = (
        [new_data.to_dict() for new_data in table_one_all]
        if table_one_all
        else table_one_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_all": table_one_all},
    }
    return res


async def get_table_three_id(db: Session, id: int):

    query = db.query(models.TableThree)
    query = query.filter(and_(models.TableThree.id == id))

    table_three_one = query.first()

    table_three_one = (
        (
            table_three_one.to_dict()
            if hasattr(table_three_one, "to_dict")
            else vars(table_three_one)
        )
        if table_three_one
        else table_three_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_one": table_three_one},
    }
    return res


async def put_table_three_id(db: Session, raw_data: schemas.PutTableThreeId):
    id: int = raw_data.id
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    query = db.query(models.TableThree)
    query = query.filter(and_(models.TableThree.id == id))
    table_three_edited_record = query.first()

    if table_three_edited_record:
        for key, value in {"id": id, "col1": col1, "col2": col2, "col3": col3}.items():
            setattr(table_three_edited_record, key, value)

        db.commit()
        db.refresh(table_three_edited_record)

        table_three_edited_record = (
            table_three_edited_record.to_dict()
            if hasattr(table_three_edited_record, "to_dict")
            else vars(table_three_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_edited_record": table_three_edited_record},
    }
    return res


async def delete_table_three_id(db: Session, id: int):

    query = db.query(models.TableThree)
    query = query.filter(and_(models.TableThree.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_three_deleted = record_to_delete.to_dict()
    else:
        table_three_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_deleted": table_three_deleted},
    }
    return res


async def get_table_two_id(db: Session, id: int):

    query = db.query(models.TableTwo)
    query = query.filter(and_(models.TableTwo.id == id))

    table_two_one = query.first()

    table_two_one = (
        (
            table_two_one.to_dict()
            if hasattr(table_two_one, "to_dict")
            else vars(table_two_one)
        )
        if table_two_one
        else table_two_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_one": table_two_one},
    }
    return res


async def put_table_one_id(db: Session, raw_data: schemas.PutTableOneId):
    id: int = raw_data.id
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    query = db.query(models.TableOne)
    query = query.filter(and_(models.TableOne.id == id))
    table_one_edited_record = query.first()

    if table_one_edited_record:
        for key, value in {"id": id, "col1": col1, "col2": col2, "col3": col3}.items():
            setattr(table_one_edited_record, key, value)

        db.commit()
        db.refresh(table_one_edited_record)

        table_one_edited_record = (
            table_one_edited_record.to_dict()
            if hasattr(table_one_edited_record, "to_dict")
            else vars(table_one_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_edited_record": table_one_edited_record},
    }
    return res


async def delete_table_one_id(db: Session, id: int):

    query = db.query(models.TableOne)
    query = query.filter(and_(models.TableOne.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_one_deleted = record_to_delete.to_dict()
    else:
        table_one_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_deleted": table_one_deleted},
    }
    return res


async def get_table_one_id(db: Session, id: int):

    query = db.query(models.TableOne)
    query = query.filter(and_(models.TableOne.id == id))

    table_one_one = query.first()

    table_one_one = (
        (
            table_one_one.to_dict()
            if hasattr(table_one_one, "to_dict")
            else vars(table_one_one)
        )
        if table_one_one
        else table_one_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_one": table_one_one},
    }
    return res


async def put_table_two_id(db: Session, raw_data: schemas.PutTableTwoId):
    id: int = raw_data.id
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    query = db.query(models.TableTwo)
    query = query.filter(and_(models.TableTwo.id == id))
    table_two_edited_record = query.first()

    if table_two_edited_record:
        for key, value in {"id": id, "col1": col1, "col2": col2, "col3": col3}.items():
            setattr(table_two_edited_record, key, value)

        db.commit()
        db.refresh(table_two_edited_record)

        table_two_edited_record = (
            table_two_edited_record.to_dict()
            if hasattr(table_two_edited_record, "to_dict")
            else vars(table_two_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_edited_record": table_two_edited_record},
    }
    return res


async def delete_table_two_id(db: Session, id: int):

    query = db.query(models.TableTwo)
    query = query.filter(and_(models.TableTwo.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_two_deleted = record_to_delete.to_dict()
    else:
        table_two_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_deleted": table_two_deleted},
    }
    return res


async def post_table_one(db: Session, raw_data: schemas.PostTableOne):
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    record_to_be_added = {"col1": col1, "col2": col2, "col3": col3}
    new_table_one = models.TableOne(**record_to_be_added)
    db.add(new_table_one)
    db.commit()
    db.refresh(new_table_one)
    table_one_inserted_record = new_table_one.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_inserted_record": table_one_inserted_record},
    }
    return res


async def post_table_two(db: Session, raw_data: schemas.PostTableTwo):
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    record_to_be_added = {"col1": col1, "col2": col2, "col3": col3}
    new_table_two = models.TableTwo(**record_to_be_added)
    db.add(new_table_two)
    db.commit()
    db.refresh(new_table_two)
    table_two_inserted_record = new_table_two.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_inserted_record": table_two_inserted_record},
    }
    return res


async def post_table_three(db: Session, raw_data: schemas.PostTableThree):
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    record_to_be_added = {"col1": col1, "col2": col2, "col3": col3}
    new_table_three = models.TableThree(**record_to_be_added)
    db.add(new_table_three)
    db.commit()
    db.refresh(new_table_three)
    table_three_inserted_record = new_table_three.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_inserted_record": table_three_inserted_record},
    }
    return res
