"""Role model — one row of the roles table."""

from app.models.base import BaseModel


class Role(BaseModel):
    table = "roles"
    fields = ['role_title', 'role_description']
