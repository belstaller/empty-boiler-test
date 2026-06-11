"""ORM models — SQLAlchemy table definitions.

These are ONLY used inside the infrastructure layer.
They must never be imported by application or domain layers.
"""

# Import models here so Alembic's env.py can discover them via Base.metadata
from src.infrastructure.database.models.item_model import ItemModel
from src.infrastructure.database.models.user_model import UserModel

__all__ = ["UserModel", "ItemModel"]
