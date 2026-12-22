from fastapi import Cookie, Depends, FastAPI, HTTPException, Request, Response
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload, selectinload

from app import auth, config, registration, schemas
from app.db import get_db
from app.matching import GroupDoc, suggest
from app.models import Event, Group, Interest, Registration, User

app = FastAPI(title="Interest-Based Group Matching API", version="0.2.0")


@app.exception_handler(registration.RegistrationError)
def registration_error(_: Request, error: registration.RegistrationError):
    return JSONResponse({"detail": error.code}, status_code=error.status)


def group_fields(group: Group) -> dict:
    return dict(id=group.id, title=group.title, description=group.description,
                interests=[i.name for i in group.interests])


def event_out(db: Session, event: Event, user: User | None) -> schemas.EventOut:
    mine = db.get(Registration, (user.id, event.id)) if user else None
    return schemas.EventOut(
        id=event.id, title=event.title, description=event.description, start_at=event.start_at,
        location=event.location, group_id=event.group_id, group_title=event.group.title,
        organizer_name=event.organizer.display_name, capacity=event.capacity,
        registered_count=registration.count_registered(db, event.id),
        my_status=mine.status if mine else None,
    )


def get_event(db: Session, event_id: int) -> Event:
    event = db.scalar(select(Event).where(Event.id == event_id)
                      .options(joinedload(Event.group), joinedload(Event.organizer))
                      .execution_options(populate_existing=True))
    if event is None:
        raise HTTPException(404, "event_not_found")
    return event


def optional_user(session: str | None = Cookie(default=None), db: Session = Depends(get_db)) -> User | None:
    try:
        return auth.current_user(session, db)
    except HTTPException:
        return None


# Accounts (FR-01, FR-02)
@app.post("/api/auth/register", status_code=201)
def register_account(data: schemas.RegisterIn, response: Response, db: Session = Depends(get_db)) -> schemas.MeOut:
    user = User(email=data.email.lower(), password_hash=auth.hasher.hash(data.password),
                display_name=data.display_name)
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        raise HTTPException(409, "email_taken")
    auth.start_session(db, user, response)
    return schemas.MeOut(id=user.id, email=user.email, display_name=user.display_name)


@app.post("/api/auth/login")
def login(data: schemas.LoginIn, response: Response, db: Session = Depends(get_db)) -> schemas.MeOut:
    user = auth.check_password(db, data.email, data.password)
    if user is None:
        raise HTTPException(401, "invalid_credentials")
    auth.start_session(db, user, response)
    return schemas.MeOut(id=user.id, email=user.email, display_name=user.display_name)


@app.post("/api/auth/logout", status_code=204)
def logout(response: Response, session: str | None = Cookie(default=None), db: Session = Depends(get_db)) -> None:
    auth.end_session(db, session, response)


@app.get("/api/me")
def me(user: User = Depends(auth.current_user)) -> schemas.MeOut:
    return schemas.MeOut(id=user.id, email=user.email, display_name=user.display_name)


# Interests (FR-04)
@app.get("/api/interests")
def interests(db: Session = Depends(get_db)) -> list[schemas.InterestOut]:
    return db.scalars(select(Interest).order_by(Interest.name)).all()


@app.get("/api/me/interests")
def my_interests(user: User = Depends(auth.current_user)) -> list[schemas.InterestOut]:
    return user.interests


@app.put("/api/me/interests")
def save_interests(data: schemas.InterestsIn, user: User = Depends(auth.current_user),
                   db: Session = Depends(get_db)) -> list[schemas.InterestOut]:
    wanted = set(data.interest_ids)
    rows = db.scalars(select(Interest).where(Interest.id.in_(wanted)).order_by(Interest.name)).all()
    if len(rows) != len(wanted):
        raise HTTPException(422, "unknown_interest")
    user.interests = list(rows)
    db.commit()
    return rows


# Groups and suggestions (FR-05, FR-06)
@app.get("/api/groups")
def groups(db: Session = Depends(get_db)) -> list[schemas.GroupOut]:
    rows = db.scalars(select(Group).options(selectinload(Group.interests)).order_by(Group.id))
    return [schemas.GroupOut(**group_fields(g)) for g in rows]


@app.get("/api/groups/suggested")
def suggested(user: User = Depends(auth.current_user), db: Session = Depends(get_db)) -> schemas.SuggestionsOut:
    rows = {g.id: g for g in db.scalars(select(Group).options(selectinload(Group.interests)))}
    docs = [GroupDoc(g.id, frozenset(i.name for i in g.interests), g.description) for g in rows.values()]
    ranked = suggest(frozenset(i.name for i in user.interests), docs, config.MATCHING_METHOD)
    return schemas.SuggestionsOut(method=config.MATCHING_METHOD, items=[
        schemas.SuggestionOut(**group_fields(rows[s.group_id]), shared_interests=list(s.shared), score=s.score)
        for s in ranked
    ])


@app.get("/api/groups/{group_id}")
def group_details(group_id: int, db: Session = Depends(get_db)) -> schemas.GroupDetails:
    group = db.get(Group, group_id)
    if group is None:
        raise HTTPException(404, "group_not_found")
    events = [schemas.EventShort(id=e.id, title=e.title, start_at=e.start_at) for e in group.events]
    return schemas.GroupDetails(**group_fields(group), events=events)


# Events and registration (FR-07 to FR-10)
@app.get("/api/events/{event_id}")
def event_details(event_id: int, user: User | None = Depends(optional_user),
                  db: Session = Depends(get_db)) -> schemas.EventOut:
    return event_out(db, get_event(db, event_id), user)


@app.patch("/api/events/{event_id}")
def edit_event(event_id: int, data: schemas.EventPatch, user: User = Depends(auth.current_user),
               db: Session = Depends(get_db)) -> schemas.EventOut:
    event = get_event(db, event_id)
    if event.organizer_id != user.id:
        raise HTTPException(403, "not_event_organizer")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(event, field, value)
    db.commit()
    return event_out(db, event, user)


@app.put("/api/events/{event_id}/registration")
def register_for_event(event_id: int, user: User = Depends(auth.current_user),
                       db: Session = Depends(get_db)) -> schemas.EventOut:
    registration.register(db, user.id, event_id)
    return event_out(db, get_event(db, event_id), user)


@app.delete("/api/events/{event_id}/registration")
def cancel_registration(event_id: int, user: User = Depends(auth.current_user),
                        db: Session = Depends(get_db)) -> schemas.EventOut:
    registration.cancel(db, user.id, event_id)
    return event_out(db, get_event(db, event_id), user)


@app.get("/api/me/registrations")
def my_registrations(user: User = Depends(auth.current_user),
                     db: Session = Depends(get_db)) -> list[schemas.MyRegistration]:
    rows = db.execute(select(Event, Registration.status).join(Registration, Registration.event_id == Event.id)
                      .where(Registration.user_id == user.id).order_by(Event.start_at))
    return [schemas.MyRegistration(event=schemas.EventShort(id=e.id, title=e.title, start_at=e.start_at), status=s)
            for e, s in rows]
