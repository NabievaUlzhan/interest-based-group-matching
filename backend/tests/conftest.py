import os

# The tests delete data, so they use only TEST_DATABASE_URL and never the development database.
os.environ["DATABASE_URL"] = os.getenv(
    "TEST_DATABASE_URL", "postgresql+psycopg://ibs:ibs@localhost:55432/ibs_test")
os.environ.setdefault("MATCHING_METHOD", "jaccard")

from datetime import datetime, timedelta, timezone  # noqa: E402

import pytest  # noqa: E402
from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import text  # noqa: E402

from app.db import Base, SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.models import Event, Group, Interest, User  # noqa: E402

assert engine.url.database.endswith("_test"), "Tests must run on a *_test database"


@pytest.fixture(scope="session", autouse=True)
def schema():
    command.upgrade(Config("alembic.ini"), "head")


@pytest.fixture(autouse=True)
def clean(schema):
    with engine.begin() as connection:
        names = ", ".join(table.name for table in Base.metadata.sorted_tables)
        connection.execute(text(f"TRUNCATE {names} RESTART IDENTITY CASCADE"))


@pytest.fixture
def db():
    with SessionLocal() as session:
        yield session


@pytest.fixture
def guest():
    return TestClient(app)


@pytest.fixture
def new_user():
    """Creates an account through the API and returns a logged-in client."""
    def create(name: str) -> TestClient:
        client = TestClient(app)
        body = {"email": f"{name}@example.com", "password": "test-password", "display_name": name.title()}
        assert client.post("/api/auth/register", json=body).status_code == 201
        return client
    return create


@pytest.fixture
def event(db, new_user):
    """An event with two places, organized by the account 'owner'."""
    owner_id = new_user("owner").get("/api/me").json()["id"]
    tags = [Interest(name="board games"), Interest(name="hiking"), Interest(name="movies")]
    group = Group(title="Game evenings", description="Weekly games", interests=tags[:1])
    db.add_all([*tags, group, Group(title="Hikers", description="Weekend walks", interests=tags[1:2])])
    row = Event(group=group, organizer=db.get(User, owner_id), title="Open meeting", description="Come and play",
                start_at=datetime.now(timezone.utc) + timedelta(days=7), location="Room 1", capacity=2)
    db.add(row)
    db.commit()
    return row
