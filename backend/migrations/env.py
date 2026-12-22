from alembic import context
from sqlalchemy import create_engine

from app import config, models  # noqa: F401  (models must be imported to fill the metadata)
from app.db import Base

url = context.config.get_main_option("sqlalchemy.url") or config.DATABASE_URL
with create_engine(url).connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
