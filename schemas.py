from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_group_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_group_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Groups(BaseModel):
    name: Optional[str]=None
    invite_code: Optional[str]=None
    creator_user_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadGroups(BaseModel):
    name: Optional[str]=None
    invite_code: Optional[str]=None
    creator_user_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GroupMemberships(BaseModel):
    user_id: int
    group_id: int
    is_admin: Optional[int]=None
    joined_at_dt: Optional[Any]=None


class ReadGroupMemberships(BaseModel):
    user_id: int
    group_id: int
    is_admin: Optional[int]=None
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[float]=None
    category: Optional[str]=None
    expense_date_dt: Optional[datetime.date]=None
    note: Optional[str]=None


class ReadExpenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[float]=None
    category: Optional[str]=None
    expense_date_dt: Optional[datetime.date]=None
    note: Optional[str]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    is_paid: Optional[int]=None
    category: Optional[str]=None


class ReadReminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    is_paid: Optional[int]=None
    category: Optional[str]=None
    class Config:
        from_attributes = True




class PostReminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    is_paid: Optional[int]=None
    category: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    category: Optional[str]=None
    expense_date_dt: Optional[Any]=None
    note: Optional[str]=None

    class Config:
        from_attributes = True



class PostGroups(BaseModel):
    name: Optional[str]=None
    invite_code: Optional[str]=None
    creator_user_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_group_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_group_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupMembershipsUserId(BaseModel):
    user_id: int = Field(...)
    group_id: int = Field(...)
    is_admin: Optional[int]=None
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    invite_code: Optional[str]=None
    creator_user_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    is_paid: Optional[int]=None
    category: Optional[str]=None

    class Config:
        from_attributes = True



class PostGroupMemberships(BaseModel):
    user_id: int = Field(...)
    group_id: int = Field(...)
    is_admin: Optional[int]=None
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutExpensesId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    category: Optional[str]=None
    expense_date_dt: Optional[Any]=None
    note: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroupMembershipsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_group_memberships_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetGroupMembershipsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_group_memberships_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroupsIdQueryParams(BaseModel):
    """Query parameter validation for get_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroupsIdQueryParams(BaseModel):
    """Query parameter validation for delete_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
