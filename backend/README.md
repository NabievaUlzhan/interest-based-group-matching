# Backend

FastAPI and PostgreSQL. The commands run from this folder unless stated otherwise.

## 1. Database

**With Docker** (from the repository root):

```bash
docker compose up -d
```

**With a local PostgreSQL 14 or newer.** Create the role `ibs` (password `ibs`, local use only) and two UTF-8 databases:

```bash
psql -d postgres -c "CREATE ROLE ibs LOGIN PASSWORD 'ibs'"
psql -d postgres -c "CREATE DATABASE ibs OWNER ibs TEMPLATE template0 ENCODING 'UTF8'"
psql -d postgres -c "CREATE DATABASE ibs_test OWNER ibs TEMPLATE template0 ENCODING 'UTF8'"
```

The defaults expect port 55432. For another port, set the variables from [.env.example](.env.example) in the terminal, for example:

```bash
export DATABASE_URL=postgresql+psycopg://ibs:ibs@localhost:5432/ibs
export TEST_DATABASE_URL=postgresql+psycopg://ibs:ibs@localhost:5432/ibs_test
```

## 2. Install and test

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/pytest
```

The tests delete data. They use only `TEST_DATABASE_URL` and stop if the database name does not end with `_test`.

## 3. Run the application

```bash
.venv/bin/alembic upgrade head
.venv/bin/python -m app.seed
.venv/bin/uvicorn app.main:app --port 8000
```

Then, in a second terminal, from the `frontend` folder:

```bash
npm ci
npm run dev
```

Open http://localhost:5173. The API description is at http://localhost:8000/docs. All demo groups and events are invented.

## 4. Proof of concept

```bash
.venv/bin/python -m poc.registration_race
.venv/bin/python -m poc.load_check
```

The method is described in [poc/README.md](poc/README.md). `load_check` needs the running application from step 3. Results are saved in `poc/results/`.
