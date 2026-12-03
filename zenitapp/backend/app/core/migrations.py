"""Aplica las migraciones de Alembic al arrancar la API."""
from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import inspect

from app.core.database import engine

_BACKEND_DIR = Path(__file__).resolve().parents[2]

# Revisión que representa el esquema que creaba `create_all` antes de usar Alembic.
BASELINE_REVISION = "0001"


def run_migrations() -> None:
    cfg = Config(str(_BACKEND_DIR / "alembic.ini"))
    cfg.attributes["configure_logger"] = False

    with engine.begin() as connection:
        cfg.attributes["connection"] = connection
        tables = set(inspect(connection).get_table_names())
        # Base creada antes de Alembic: ya tiene el esquema inicial, solo se marca.
        if "alembic_version" not in tables and "users" in tables:
            command.stamp(cfg, BASELINE_REVISION)
        command.upgrade(cfg, "head")
