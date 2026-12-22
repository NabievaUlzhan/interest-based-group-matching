from datetime import datetime

from sqlalchemy import (
    CheckConstraint, Column, DateTime, ForeignKey, Index, String, Table, Text, func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base

user_interests = Table(
    "user_interests", Base.metadata,
    Column("user_id", ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
    Column("interest_id", ForeignKey("interests.id"), primary_key=True),
)
group_interests = Table(
    "group_interests", Base.metadata,
    Column("group_id", ForeignKey("groups.id", ondelete="CASCADE"), primary_key=True),
    Column("interest_id", ForeignKey("interests.id"), primary_key=True, index=True),
)


class Interest(Base):
    __tablename__ = "interests"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    display_name: Mapped[str] = mapped_column(String(80))
    interests: Mapped[list[Interest]] = relationship(secondary=user_interests, order_by=Interest.name)


class UserSession(Base):
    """Server-side login session (ADR-002). Only the hash of the token is stored."""
    __tablename__ = "sessions"
    token_hash: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))


class Group(Base):
    __tablename__ = "groups"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text)
    interests: Mapped[list[Interest]] = relationship(secondary=group_interests, order_by=Interest.name)
    events: Mapped[list["Event"]] = relationship(back_populates="group", order_by="Event.start_at")


class Event(Base):
    __tablename__ = "events"
    __table_args__ = (CheckConstraint("capacity IS NULL OR capacity > 0", name="ck_event_capacity"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id"), index=True)
    organizer_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    title: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text)
    start_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    location: Mapped[str] = mapped_column(String(200))
    capacity: Mapped[int | None]
    group: Mapped[Group] = relationship(back_populates="events")
    organizer: Mapped[User] = relationship()


class Registration(Base):
    """One row per user and event; cancelling and registering again update the same row."""
    __tablename__ = "registrations"
    __table_args__ = (
        CheckConstraint("status IN ('registered', 'cancelled')", name="ck_registration_status"),
        CheckConstraint("(status = 'cancelled') = (cancelled_at IS NOT NULL)", name="ck_registration_cancelled_at"),
        Index("ix_registrations_event_status", "event_id", "status"),
    )
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    event_id: Mapped[int] = mapped_column(ForeignKey("events.id"), primary_key=True)
    status: Mapped[str] = mapped_column(String(12))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    cancelled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
