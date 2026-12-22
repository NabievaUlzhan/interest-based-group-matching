"""Settings come from environment variables so that no secret is stored in Git."""
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://ibs:ibs@localhost:55432/ibs")
# Jaccard stays the default until the evaluation protocol selects another method.
MATCHING_METHOD = os.getenv("MATCHING_METHOD", "jaccard")
COOKIE_SECURE = os.getenv("COOKIE_SECURE", "false").lower() == "true"
SESSION_HOURS = 24
