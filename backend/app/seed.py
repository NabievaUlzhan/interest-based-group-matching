"""Fictional demo data. Run: python -m app.seed (does nothing if groups already exist)."""
import secrets
from datetime import datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import hasher
from app.db import SessionLocal
from app.models import Event, Group, Interest, User

GROUPS = [
    ("Astana Board Game Evenings", "Weekly strategy and party games. Beginners are welcome.", ["board games", "strategy"]),
    ("Weekend Hikers", "Short hikes outside the city with photo stops.", ["hiking", "photography", "travel"]),
    ("City Photo Walks", "Two-hour photo walks on the left bank.", ["photography"]),
    ("Beginner Volleyball", "Friendly volleyball training for people who have never played.", ["volleyball", "fitness"]),
    ("Ice Skating Together", "Evening skating for all levels.", ["ice skating", "fitness"]),
    ("Python Study Circle", "Small programming tasks solved together.", ["programming", "study"]),
    ("Movie Discussion Club", "We watch a film and talk about it.", ["movies", "languages"]),
    ("Cook and Taste", "Simple recipes from different countries.", ["cooking", "travel"]),
]


def seed(db: Session) -> None:
    if db.scalar(select(Group.id).limit(1)):
        return
    names = sorted({tag for *_, tags in GROUPS for tag in tags} | {"music", "running"})
    interests = {name: Interest(name=name) for name in names}
    # Nobody can log in as the demo organizer: the password is random and is not kept.
    organizer = User(email="organizer@example.com", display_name="Demo Organizer",
                     password_hash=hasher.hash(secrets.token_urlsafe(24)))
    db.add_all([*interests.values(), organizer])
    evening = datetime.now(timezone.utc).replace(hour=14, minute=0, second=0, microsecond=0)
    for number, (title, description, tags) in enumerate(GROUPS, start=1):
        group = Group(title=title, description=description, interests=[interests[t] for t in tags])
        group.events.append(Event(
            organizer=organizer, title=f"{title}: open meeting", description=description,
            start_at=evening + timedelta(days=30 + number), location="Demo location, Astana",
            capacity=None if number % 2 else 12,
        ))
        db.add(group)
        db.flush()
    db.commit()


if __name__ == "__main__":
    with SessionLocal() as session:
        seed(session)
    print("Demo data is ready.")
