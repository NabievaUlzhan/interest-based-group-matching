"""Accounts and server-side sessions (FR-01, FR-02, NFR-03, ADR-002)."""
import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import Cookie, Depends, HTTPException, Response
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import config
from app.db import get_db
from app.models import User, UserSession

COOKIE = "session"
hasher = PasswordHasher()
# Checked when the e-mail is unknown, so both failures take a similar time.
_DUMMY_HASH = hasher.hash("unknown-user")


def _digest(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def check_password(db: Session, email: str, password: str) -> User | None:
    user = db.scalar(select(User).where(User.email == email.lower()))
    try:
        hasher.verify(user.password_hash if user else _DUMMY_HASH, password)
    except VerifyMismatchError:
        return None
    return user


def start_session(db: Session, user: User, response: Response) -> None:
    token = secrets.token_urlsafe(32)
    lifetime = timedelta(hours=config.SESSION_HOURS)
    db.add(UserSession(token_hash=_digest(token), user_id=user.id, expires_at=datetime.now(timezone.utc) + lifetime))
    db.commit()
    response.set_cookie(
        COOKIE, token, max_age=int(lifetime.total_seconds()),
        httponly=True, samesite="strict", secure=config.COOKIE_SECURE,
    )


def end_session(db: Session, token: str | None, response: Response) -> None:
    row = db.get(UserSession, _digest(token)) if token else None
    if row:
        db.delete(row)
        db.commit()
    response.delete_cookie(COOKIE)


def current_user(session: str | None = Cookie(default=None), db: Session = Depends(get_db)) -> User:
    row = db.get(UserSession, _digest(session)) if session else None
    if row is None or row.expires_at <= datetime.now(timezone.utc):
        raise HTTPException(401, "login_required")
    return db.get(User, row.user_id)
