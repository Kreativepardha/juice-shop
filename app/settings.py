"""Runtime settings for the support console."""
import os

ADMIN_USER = os.environ.get("ADMIN_USER", "admin")
ADMIN_PASSWORD = os.environ["ADMIN_PASSWORD"]
SESSION_SIGNING_KEY = os.environ["SESSION_SIGNING_KEY"]
DEBUG = os.environ.get("DEBUG") == "1"
