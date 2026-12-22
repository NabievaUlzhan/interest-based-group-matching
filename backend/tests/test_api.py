from datetime import datetime, timedelta, timezone

import pytest

from app.models import Event, User, UserSession


def test_at01_registration_validates_input(guest):
    body = {"email": "a@example.com", "password": "test-password", "display_name": "A"}
    for wrong in ({"email": "no"}, {"password": "short"}, {"display_name": ""}):
        assert guest.post("/api/auth/register", json=body | wrong).status_code == 422
    assert guest.post("/api/auth/register", json=body).status_code == 201
    duplicate = guest.post("/api/auth/register", json=body | {"email": "A@example.com"})
    assert (duplicate.status_code, duplicate.json()["detail"]) == (409, "email_taken")


def test_at02_login_and_logout(guest, new_user):
    new_user("aida")
    good = {"email": "aida@example.com", "password": "test-password"}
    wrong_password = guest.post("/api/auth/login", json=good | {"password": "wrong-password"})
    unknown_email = guest.post("/api/auth/login", json=good | {"email": "nobody@example.com"})
    assert wrong_password.status_code == unknown_email.status_code == 401
    assert wrong_password.json() == unknown_email.json()
    assert guest.post("/api/auth/login", json=good).status_code == 200
    token = guest.cookies["session"]
    assert guest.get("/api/me").status_code == 200
    assert guest.post("/api/auth/logout").status_code == 204
    guest.cookies.set("session", token)  # a copied old token must not work either
    assert guest.get("/api/me").status_code == 401


def test_at02_expired_session_is_rejected(db, new_user):
    client = new_user("aida")
    db.query(UserSession).update({"expires_at": datetime.now(timezone.utc) - timedelta(seconds=1)})
    db.commit()
    assert client.get("/api/me").status_code == 401


def test_at03_secrets_are_not_stored_in_plain_text(db, new_user):
    client = new_user("aida")
    assert db.query(User).one().password_hash.startswith("$argon2id$")
    assert db.query(UserSession).one().token_hash != client.cookies["session"]


def test_at04_interests_are_saved(event, new_user):
    client = new_user("aida")
    ids = [i["id"] for i in client.get("/api/interests").json()][:2]
    assert client.put("/api/me/interests", json={"interest_ids": ids}).status_code == 200
    assert [i["id"] for i in client.get("/api/me/interests").json()] == ids
    assert client.put("/api/me/interests", json={"interest_ids": [999]}).status_code == 422
    assert [i["id"] for i in client.get("/api/me/interests").json()] == ids


def test_at05_guest_sees_groups_and_events_without_private_data(event, guest):
    responses = [guest.get(p) for p in ("/api/groups", "/api/groups/1", f"/api/events/{event.id}")]
    for response in responses:
        assert response.status_code == 200
        assert "@example.com" not in response.text and "password" not in response.text
    details = responses[2].json()
    assert details["organizer_name"] == "Owner" and details["registered_count"] == 0
    assert guest.get("/api/groups/999").status_code == guest.get("/api/events/999").status_code == 404


def test_at06_suggestions_show_shared_interests(event, new_user):
    client = new_user("aida")
    assert client.get("/api/groups/suggested").json()["items"] == []
    wanted = next(i["id"] for i in client.get("/api/interests").json() if i["name"] == "board games")
    client.put("/api/me/interests", json={"interest_ids": [wanted]})
    items = client.get("/api/groups/suggested").json()["items"]
    assert [(i["title"], i["shared_interests"]) for i in items] == [("Game evenings", ["board games"])]


def test_at08_register_repeat_cancel_register_again(event, new_user):
    client, url = new_user("aida"), f"/api/events/{event.id}/registration"
    assert client.delete(url).status_code == 404
    for _ in range(2):
        body = client.put(url).json()
        assert (body["my_status"], body["registered_count"]) == ("registered", 1)
    assert client.get("/api/me/registrations").json()[0]["status"] == "registered"
    body = client.delete(url).json()
    assert (body["my_status"], body["registered_count"]) == ("cancelled", 0)
    assert client.get("/api/me/registrations").json()[0]["status"] == "cancelled"
    assert client.put(url).json()["my_status"] == "registered"
    assert len(client.get("/api/me/registrations").json()) == 1


def test_at09_full_event_is_rejected_until_a_place_is_free(event, new_user):
    url = f"/api/events/{event.id}/registration"
    first, second, third = (new_user(n) for n in ("aida", "timur", "dana"))
    assert first.put(url).status_code == second.put(url).status_code == 200
    rejected = third.put(url)
    assert (rejected.status_code, rejected.json()["detail"]) == (409, "event_full")
    first.delete(url)
    assert third.put(url).status_code == 200


def test_at10_started_event_is_closed(db, event, new_user):
    client, url = new_user("aida"), f"/api/events/{event.id}/registration"
    client.put(url)
    db.get(Event, event.id).start_at = datetime.now(timezone.utc) - timedelta(minutes=1)
    db.commit()
    assert client.put(url).status_code == client.delete(url).status_code == 409


@pytest.mark.parametrize("method,path", [
    ("GET", "/api/me"), ("GET", "/api/me/interests"), ("PUT", "/api/me/interests"),
    ("GET", "/api/groups/suggested"), ("GET", "/api/me/registrations"), ("PATCH", "/api/events/1"),
    ("PUT", "/api/events/1/registration"), ("DELETE", "/api/events/1/registration"),
])
def test_at12_guest_is_rejected(event, guest, method, path):
    assert guest.request(method, path, json={}).status_code == 401


def test_at12_only_the_organizer_edits_the_event(event, guest, new_user):
    url = f"/api/events/{event.id}"
    assert new_user("aida").patch(url, json={"title": "Stolen"}).status_code == 403
    guest.post("/api/auth/login", json={"email": "owner@example.com", "password": "test-password"})
    assert guest.patch(url, json={"start_at": "2020-01-01T10:00:00Z"}).status_code == 422
    assert guest.patch(url, json={"title": None}).status_code == 422
    assert guest.patch(url, json={"title": "New title"}).json()["title"] == "New title"
