import os

PRODUCTION = os.getenv("SKI_PRODUCTION", "False").lower() in ["true", "1", "t"]

if PRODUCTION:
    PORT = 80
else:
    PORT = 8000

POSTGRES_USER = open("secrets/postgres_user.secret").read().strip()
POSTGRES_PASSWORD = open("secrets/postgres_password.secret").read().strip()

if PRODUCTION:
    POSTGRES_HOST = "super_chill_ski_club_postgres"
else:
    POSTGRES_HOST = "localhost"

POSTGRES_PORT = 5432
POSTGRES_DB = "ski"

if PRODUCTION:
    MINIO_URL = "minio.manav.dev"
else:
    MINIO_URL = "localhost:9000"

MINIO_ACCESS_KEY = open("secrets/minio_access_key.secret").read().strip()
MINIO_SECRET_KEY = open("secrets/minio_secret_key.secret").read().strip()

LOGIN_SECRET = open("secrets/login_secret.secret").read().strip()

SQLALCHEMY_POSTGRES_DATABASE_URI = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
