"""City model — one row of the cities table."""

from app.models.base import BaseModel


class City(BaseModel):
    table = "cities"
    fields = ['city']
