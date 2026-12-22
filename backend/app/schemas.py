"""API data formats. Public models never contain an e-mail address or a password hash (NFR-04)."""
from datetime import datetime, timezone

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    display_name: str = Field(min_length=1, max_length=80)


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class MeOut(BaseModel):
    id: int
    email: str
    display_name: str


class InterestOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class InterestsIn(BaseModel):
    interest_ids: list[int] = Field(max_length=20)


class GroupOut(BaseModel):
    id: int
    title: str
    description: str
    interests: list[str]


class SuggestionOut(GroupOut):
    shared_interests: list[str]
    score: float


class SuggestionsOut(BaseModel):
    method: str
    items: list[SuggestionOut]


class EventShort(BaseModel):
    id: int
    title: str
    start_at: datetime


class GroupDetails(GroupOut):
    events: list[EventShort]


class EventOut(EventShort):
    description: str
    location: str
    group_id: int
    group_title: str
    organizer_name: str
    capacity: int | None
    registered_count: int
    my_status: str | None


class EventPatch(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, min_length=1)
    location: str | None = Field(default=None, min_length=1, max_length=200)
    start_at: datetime | None = None

    @field_validator("*")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("null is not allowed")
        return value

    @field_validator("start_at")
    @classmethod
    def in_future(cls, value: datetime):
        if value.tzinfo is None or value <= datetime.now(timezone.utc):
            raise ValueError("start_at must be a future time with a time zone")
        return value


class MyRegistration(BaseModel):
    event: EventShort
    status: str
