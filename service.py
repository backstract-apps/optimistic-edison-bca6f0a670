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


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_reminders_id(db: Session, id: int):

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))

    reminders_one = query.first()

    reminders_one = (
        (
            reminders_one.to_dict()
            if hasattr(reminders_one, "to_dict")
            else vars(reminders_one)
        )
        if reminders_one
        else reminders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_one": reminders_one},
    }
    return res


async def post_reminders(db: Session, raw_data: schemas.PostReminders):
    group_id: int = raw_data.group_id
    title: str = raw_data.title
    due_date_dt: datetime.date = convert_to_datetime(raw_data.due_date_dt)
    is_paid: int = raw_data.is_paid
    category: str = raw_data.category

    record_to_be_added = {
        "title": title,
        "is_paid": is_paid,
        "category": category,
        "group_id": group_id,
        "due_date_dt": due_date_dt,
    }
    new_reminders = models.Reminders(**record_to_be_added)
    db.add(new_reminders)
    db.commit()
    # db.refresh(new_reminders)
    reminders_inserted_record = new_reminders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_inserted_record": reminders_inserted_record},
    }
    return res


async def post_expenses(db: Session, raw_data: schemas.PostExpenses):
    group_id: int = raw_data.group_id
    user_id: int = raw_data.user_id
    amount: float = raw_data.amount
    category: str = raw_data.category
    expense_date_dt: datetime.date = convert_to_datetime(raw_data.expense_date_dt)
    note: str = raw_data.note

    record_to_be_added = {
        "note": note,
        "amount": amount,
        "user_id": user_id,
        "category": category,
        "group_id": group_id,
        "expense_date_dt": expense_date_dt,
    }
    new_expenses = models.Expenses(**record_to_be_added)
    db.add(new_expenses)
    db.commit()
    # db.refresh(new_expenses)
    expenses_inserted_record = new_expenses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_inserted_record": expenses_inserted_record},
    }
    return res


async def get_reminders(db: Session):

    query = db.query(models.Reminders)

    reminders_all = query.all()
    reminders_all = (
        [new_data.to_dict() for new_data in reminders_all]
        if reminders_all
        else reminders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_all": reminders_all},
    }
    return res


async def post_groups(db: Session, raw_data: schemas.PostGroups):
    name: str = raw_data.name
    invite_code: str = raw_data.invite_code
    creator_user_id: int = raw_data.creator_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "invite_code": invite_code,
        "created_at_dt": created_at_dt,
        "creator_user_id": creator_user_id,
    }
    new_groups = models.Groups(**record_to_be_added)
    db.add(new_groups)
    db.commit()
    # db.refresh(new_groups)
    groups_inserted_record = new_groups.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_inserted_record": groups_inserted_record},
    }
    return res


async def get_group_memberships(db: Session):

    query = db.query(models.GroupMemberships)

    group_memberships_all = query.all()
    group_memberships_all = (
        [new_data.to_dict() for new_data in group_memberships_all]
        if group_memberships_all
        else group_memberships_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_memberships_all": group_memberships_all},
    }
    return res


async def get_expenses(db: Session):

    query = db.query(models.Expenses)

    expenses_all = query.all()
    expenses_all = (
        [new_data.to_dict() for new_data in expenses_all]
        if expenses_all
        else expenses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_all": expenses_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_expenses_id(db: Session, id: int):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    expenses_one = query.first()

    expenses_one = (
        (
            expenses_one.to_dict()
            if hasattr(expenses_one, "to_dict")
            else vars(expenses_one)
        )
        if expenses_one
        else expenses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_one": expenses_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    current_group_id: int = raw_data.current_group_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "username": username,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "current_group_id": current_group_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    current_group_id: int = raw_data.current_group_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "current_group_id": current_group_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_groups(db: Session):

    query = db.query(models.Groups)

    groups_all = query.all()
    groups_all = (
        [new_data.to_dict() for new_data in groups_all] if groups_all else groups_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_all": groups_all},
    }
    return res


async def put_group_memberships_user_id(
    db: Session, raw_data: schemas.PutGroupMembershipsUserId
):
    user_id: int = raw_data.user_id
    group_id: int = raw_data.group_id
    is_admin: int = raw_data.is_admin
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    query = db.query(models.GroupMemberships)
    query = query.filter(and_(models.GroupMemberships.user_id == user_id))
    group_memberships_edited_record = query.first()

    if group_memberships_edited_record:
        for key, value in {
            "user_id": user_id,
            "group_id": group_id,
            "is_admin": is_admin,
            "joined_at_dt": joined_at_dt,
        }.items():
            setattr(group_memberships_edited_record, key, value)

        db.commit()

        # db.refresh(group_memberships_edited_record)

        group_memberships_edited_record = (
            group_memberships_edited_record.to_dict()
            if hasattr(group_memberships_edited_record, "to_dict")
            else vars(group_memberships_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_memberships_edited_record": group_memberships_edited_record},
    }
    return res


async def put_groups_id(db: Session, raw_data: schemas.PutGroupsId):
    id: int = raw_data.id
    name: str = raw_data.name
    invite_code: str = raw_data.invite_code
    creator_user_id: int = raw_data.creator_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Groups)
    query = query.filter(and_(models.Groups.id == id))
    groups_edited_record = query.first()

    if groups_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "invite_code": invite_code,
            "created_at_dt": created_at_dt,
            "creator_user_id": creator_user_id,
        }.items():
            setattr(groups_edited_record, key, value)

        db.commit()

        # db.refresh(groups_edited_record)

        groups_edited_record = (
            groups_edited_record.to_dict()
            if hasattr(groups_edited_record, "to_dict")
            else vars(groups_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_edited_record": groups_edited_record},
    }
    return res


async def delete_group_memberships_user_id(db: Session, user_id: int):

    query = db.query(models.GroupMemberships)
    query = query.filter(and_(models.GroupMemberships.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        group_memberships_deleted = record_to_delete.to_dict()
    else:
        group_memberships_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_memberships_deleted": group_memberships_deleted},
    }
    return res


async def get_group_memberships_user_id(db: Session, user_id: int):

    query = db.query(models.GroupMemberships)
    query = query.filter(and_(models.GroupMemberships.user_id == user_id))

    group_memberships_one = query.first()

    group_memberships_one = (
        (
            group_memberships_one.to_dict()
            if hasattr(group_memberships_one, "to_dict")
            else vars(group_memberships_one)
        )
        if group_memberships_one
        else group_memberships_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_memberships_one": group_memberships_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_reminders_id(db: Session, raw_data: schemas.PutRemindersId):
    id: int = raw_data.id
    group_id: int = raw_data.group_id
    title: str = raw_data.title
    due_date_dt: datetime.date = convert_to_datetime(raw_data.due_date_dt)
    is_paid: int = raw_data.is_paid
    category: str = raw_data.category

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))
    reminders_edited_record = query.first()

    if reminders_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "is_paid": is_paid,
            "category": category,
            "group_id": group_id,
            "due_date_dt": due_date_dt,
        }.items():
            setattr(reminders_edited_record, key, value)

        db.commit()

        # db.refresh(reminders_edited_record)

        reminders_edited_record = (
            reminders_edited_record.to_dict()
            if hasattr(reminders_edited_record, "to_dict")
            else vars(reminders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_edited_record": reminders_edited_record},
    }
    return res


async def delete_expenses_id(db: Session, id: int):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        expenses_deleted = record_to_delete.to_dict()
    else:
        expenses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_deleted": expenses_deleted},
    }
    return res


async def get_groups_id(db: Session, id: int):

    query = db.query(models.Groups)
    query = query.filter(and_(models.Groups.id == id))

    groups_one = query.first()

    groups_one = (
        (groups_one.to_dict() if hasattr(groups_one, "to_dict") else vars(groups_one))
        if groups_one
        else groups_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_one": groups_one},
    }
    return res


async def post_group_memberships(db: Session, raw_data: schemas.PostGroupMemberships):
    user_id: int = raw_data.user_id
    group_id: int = raw_data.group_id
    is_admin: int = raw_data.is_admin
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "group_id": group_id,
        "is_admin": is_admin,
        "joined_at_dt": joined_at_dt,
    }
    new_group_memberships = models.GroupMemberships(**record_to_be_added)
    db.add(new_group_memberships)
    db.commit()
    # db.refresh(new_group_memberships)
    group_memberships_inserted_record = new_group_memberships.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "group_memberships_inserted_record": group_memberships_inserted_record
        },
    }
    return res


async def put_expenses_id(db: Session, raw_data: schemas.PutExpensesId):
    id: int = raw_data.id
    group_id: int = raw_data.group_id
    user_id: int = raw_data.user_id
    amount: float = raw_data.amount
    category: str = raw_data.category
    expense_date_dt: datetime.date = convert_to_datetime(raw_data.expense_date_dt)
    note: str = raw_data.note

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))
    expenses_edited_record = query.first()

    if expenses_edited_record:
        for key, value in {
            "id": id,
            "note": note,
            "amount": amount,
            "user_id": user_id,
            "category": category,
            "group_id": group_id,
            "expense_date_dt": expense_date_dt,
        }.items():
            setattr(expenses_edited_record, key, value)

        db.commit()

        # db.refresh(expenses_edited_record)

        expenses_edited_record = (
            expenses_edited_record.to_dict()
            if hasattr(expenses_edited_record, "to_dict")
            else vars(expenses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_edited_record": expenses_edited_record},
    }
    return res


async def delete_reminders_id(db: Session, id: int):

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reminders_deleted = record_to_delete.to_dict()
    else:
        reminders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_deleted": reminders_deleted},
    }
    return res


async def delete_groups_id(db: Session, id: int):

    query = db.query(models.Groups)
    query = query.filter(and_(models.Groups.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        groups_deleted = record_to_delete.to_dict()
    else:
        groups_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_deleted": groups_deleted},
    }
    return res
