"""TruckCategory model — one row of the truck_categories table."""

from app.models.base import BaseModel


class TruckCategory(BaseModel):
    table = "truck_categories"
    fields = ['truck_category']
