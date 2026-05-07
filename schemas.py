from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Notifications(BaseModel):
    user_id: int
    todo_id: Optional[Union[int, float]]=None
    message: str
    is_read: int
    notification_type: str
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: int
    todo_id: Optional[Union[int, float]]=None
    message: str
    is_read: int
    notification_type: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    full_name: str
    avatar_url: Optional[str]=None
    hr_role: Optional[str]=None
    auth_provider: str
    google_id: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    full_name: str
    avatar_url: Optional[str]=None
    hr_role: Optional[str]=None
    auth_provider: str
    google_id: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Sessions(BaseModel):
    user_id: int
    token_hash: str
    expires_at_dt: Any
    created_at_dt: Optional[Any]=None


class ReadSessions(BaseModel):
    user_id: int
    token_hash: str
    expires_at_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Todos(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    category: str
    priority: str
    status: str
    due_date: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTodos(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    category: str
    priority: str
    status: str
    due_date: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTodos(BaseModel):
    user_id: int = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    category: str = Field(..., max_length=50)
    priority: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    due_date: Optional[str]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: int = Field(...)
    full_name: str = Field(..., max_length=100)
    avatar_url: Optional[str]=None
    hr_role: Optional[str]=None
    auth_provider: str = Field(..., max_length=20)
    google_id: Optional[str]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: str = Field(..., max_length=100)
    avatar_url: Optional[str]=None
    hr_role: Optional[str]=None
    auth_provider: str = Field(..., max_length=20)
    google_id: Optional[str]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTodosId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    category: str = Field(..., max_length=50)
    priority: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    due_date: Optional[str]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Union[int, float] = Field(...)
    todo_id: Optional[Union[int, float]]=None
    message: str = Field(..., max_length=500)
    is_read: Union[int, float] = Field(...)
    notification_type: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    todo_id: Optional[Union[int, float]]=None
    message: str = Field(..., max_length=500)
    is_read: Union[int, float] = Field(...)
    notification_type: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSessions(BaseModel):
    user_id: Union[int, float] = Field(...)
    token_hash: str = Field(..., max_length=100)
    expires_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    token_hash: str = Field(..., max_length=100)
    expires_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTodosIdQueryParams(BaseModel):
    """Query parameter validation for get_todos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTodosIdQueryParams(BaseModel):
    """Query parameter validation for delete_todos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
