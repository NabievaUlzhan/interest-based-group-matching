"""PoC: which registration strategy keeps the capacity rule under simultaneous requests?

Run from backend/:  python -m poc.registration_race
Uses only TEST_DATABASE_URL. Question, success criterion and method: poc/README.md.
"""
import csv
import json
import os
import platform
import statistics
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from threading import Barrier

os.environ["DATABASE_URL"] = os.getenv(
    "TEST_DATABASE_URL", "postgresql+psycopg://ibs:ibs@localhost:55432/ibs_test")

from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402
from sqlalchemy import create_engine, func, select, text  # noqa: E402
from sqlalchemy.exc import IntegrityError, OperationalError  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app import config, registration  # noqa: E402
from app.db import Base  # noqa: E402
from app.models import Event, Group, Registration, User  # noqa: E402

ROUNDS, USERS, CAPACITY, SAME_USER = 30, 50, 10, 20
MAX_RETRIES = 100
OUT = Path(__file__).parent / "results"

engine = create_engine(config.DATABASE_URL, pool_size=USERS, max_overflow=0)
serializable = engine.execution_options(isolation_level="SERIALIZABLE")


def check_then_insert(db: Session, user_id: int, event_id: int) -> None:
    """The same rules as the application, but without a lock."""
    event = db.get(Event, event_id)
    if db.get(Registration, (user_id, event_id)):
        return
    if registration.count_registered(db, event_id) >= event.capacity:
        raise registration.RegistrationError("event_full", 409)
    db.add(Registration(user_id=user_id, event_id=event_id, status="registered"))
    db.commit()


def attempt(strategy: str, user_id: int, event_id: int) -> tuple[str, int]:
    """Returns the outcome and the number of retries."""
    for retry in range(MAX_RETRIES + 1):
        with Session(serializable if strategy == "serializable" else engine) as db:
            try:
                (registration.register if strategy == "row_lock" else check_then_insert)(db, user_id, event_id)
                return "registered", retry
            except registration.RegistrationError as error:
                return error.code, retry
            except IntegrityError:
                db.rollback()
                if strategy != "serializable":
                    return "database_error", retry
            except OperationalError:  # serialization failure: the transaction must be repeated
                db.rollback()
    return "gave_up", MAX_RETRIES


def run_round(strategy: str, scenario: str, number: int) -> dict:
    users = list(range(1, USERS + 1)) if scenario == "many_users" else [1] * SAME_USER
    with Session(engine) as db:
        event = Event(group_id=1, organizer_id=1, title="PoC", description="PoC", location="PoC",
                      start_at=datetime.now(timezone.utc) + timedelta(days=1), capacity=CAPACITY)
        db.add(event)
        db.commit()
        event_id = event.id
    barrier = Barrier(len(users))

    def request(user_id: int):
        barrier.wait()
        start = time.perf_counter()
        outcome, retries = attempt(strategy, user_id, event_id)
        return outcome, retries, (time.perf_counter() - start) * 1000

    with ThreadPoolExecutor(len(users)) as pool:
        results = list(pool.map(request, users))
    with Session(engine) as db:
        stored = registration.count_registered(db, event_id)
        rows = db.scalar(select(func.count()).select_from(Registration).where(Registration.event_id == event_id))
    expected = CAPACITY if scenario == "many_users" else 1
    return dict(strategy=strategy, scenario=scenario, round=number, stored=stored, rows=rows, expected=expected,
                overbooked=max(0, stored - CAPACITY), errors=sum(o in ("database_error", "gave_up") for o, *_ in results),
                retries=sum(r for _, r, _ in results), times=[t for *_, t in results])


def main() -> None:
    assert engine.url.database.endswith("_test"), "The PoC deletes data and must use a *_test database"
    command.upgrade(Config("alembic.ini"), "head")
    with engine.begin() as connection:
        connection.execute(text(f"TRUNCATE {', '.join(t.name for t in Base.metadata.sorted_tables)} RESTART IDENTITY CASCADE"))
    with Session(engine) as db:
        db.add_all([User(email=f"poc{i}@example.com", password_hash="-", display_name="PoC") for i in range(USERS)])
        db.add(Group(title="PoC", description="PoC"))
        db.commit()
        server = db.scalar(text("SHOW server_version"))

    summary, raw = [], []
    for scenario in ("many_users", "same_user"):
        for strategy in ("no_lock", "row_lock", "serializable"):
            run_round(strategy, scenario, 0)  # warm-up, not counted
            rounds = [run_round(strategy, scenario, n) for n in range(1, ROUNDS + 1)]
            times = [t for r in rounds for t in r["times"]]
            summary.append(dict(
                scenario=scenario, strategy=strategy, rounds=ROUNDS, requests=len(times),
                rounds_with_wrong_count=sum(r["stored"] != r["expected"] for r in rounds),
                rounds_overbooked=sum(r["overbooked"] > 0 for r in rounds),
                worst_stored=max(r["stored"] for r in rounds),
                errors=sum(r["errors"] for r in rounds), retries=sum(r["retries"] for r in rounds),
                p50_ms=round(statistics.median(times), 1),
                p95_ms=round(statistics.quantiles(times, n=20)[-1], 1), max_ms=round(max(times), 1)))
            raw += [{k: v for k, v in r.items() if k != "times"} for r in rounds]
            print(summary[-1])

    OUT.mkdir(exist_ok=True)
    environment = dict(run_at=datetime.now().astimezone().isoformat(timespec="seconds"), postgresql=server,
                       python=platform.python_version(), system=platform.platform(), cpu_count=os.cpu_count())
    (OUT / "registration_race.json").write_text(json.dumps(dict(
        environment=environment, settings=dict(rounds=ROUNDS, users=USERS, capacity=CAPACITY, same_user_requests=SAME_USER),
        summary=summary), indent=2) + "\n")
    with open(OUT / "registration_race_rounds.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, raw[0].keys())
        writer.writeheader()
        writer.writerows(raw)


if __name__ == "__main__":
    main()
