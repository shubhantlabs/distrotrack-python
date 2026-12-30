"""User model — one row of the users table."""

from app.models.base import BaseModel


class User(BaseModel):
    table = "users"
    fields = ['name', 'email', 'password', 'id_role']
