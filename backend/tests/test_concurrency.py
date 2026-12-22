"""AT-11: simultaneous registrations through the HTTP API (SC-7, ADR-001)."""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from sqlalchemy import func, select

from app.models import Registration


def send_together(calls):
    barrier = Barrier(len(calls))

    def run(call):
        barrier.wait()
        return call().status_code

    with ThreadPoolExecutor(len(calls)) as pool:
        return list(pool.map(run, calls))


def test_at11_last_places_are_not_oversold(db, event, new_user):
    clients = [new_user(f"user{i}") for i in range(10)]
    url = f"/api/events/{event.id}/registration"
    codes = send_together([lambda c=c: c.put(url) for c in clients])
    assert sorted(codes) == [200] * 2 + [409] * 8
    assert db.scalar(select(func.count()).select_from(Registration)) == 2


def test_at11_one_user_sends_the_same_request_many_times(db, event, new_user):
    client, url = new_user("aida"), f"/api/events/{event.id}/registration"
    assert send_together([lambda: client.put(url)] * 10) == [200] * 10
    assert db.scalar(select(func.count()).select_from(Registration)) == 1
