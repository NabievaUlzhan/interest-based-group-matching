"""Event registration rules (FR-09, BR-02 to BR-05, ADR-001).

The event row is locked first, so all changes to one event are processed one
after another and the capacity check can never use an outdated count.
"""
from datetime import datetime, timezone

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Event, Registration


class RegistrationError(Exception):
    def __init__(self, code: str, status: int):
        super().__init__(code)
        self.code, self.status = code, status


def _lock_event(db: Session, event_id: int) -> Event:
    event = db.scalar(select(Event).where(Event.id == event_id).with_for_update())
    if event is None:
        raise RegistrationError("event_not_found", 404)
    if event.start_at <= datetime.now(timezone.utc):
        raise RegistrationError("event_started", 409)
    return event


def count_registered(db: Session, event_id: int) -> int:
    return db.scalar(
        select(func.count()).select_from(Registration)
        .where(Registration.event_id == event_id, Registration.status == "registered")
    )


def register(db: Session, user_id: int, event_id: int) -> None:
    """Repeating the call is safe: an existing registration is kept as it is."""
    event = _lock_event(db, event_id)
    row = db.get(Registration, (user_id, event_id))
    if row is None or row.status == "cancelled":
        if event.capacity is not None and count_registered(db, event_id) >= event.capacity:
            raise RegistrationError("event_full", 409)
        if row is None:
            db.add(Registration(user_id=user_id, event_id=event_id, status="registered"))
        else:
            row.status, row.cancelled_at = "registered", None
    db.commit()


def cancel(db: Session, user_id: int, event_id: int) -> None:
    _lock_event(db, event_id)
    row = db.get(Registration, (user_id, event_id))
    if row is None:
        raise RegistrationError("not_registered", 404)
    if row.status == "registered":
        row.status, row.cancelled_at = "cancelled", datetime.now(timezone.utc)
    db.commit()
