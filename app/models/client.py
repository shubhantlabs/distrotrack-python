"""Client model — one row of the clients table."""

from app.models.base import BaseModel


class Client(BaseModel):
    table = "clients"
    fields = ['code_client', 'name_client', 'id_city', 'address']
