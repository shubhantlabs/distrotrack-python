"""Mapping model — one row of the mappings table."""

from app.models.base import BaseModel


class Mapping(BaseModel):
    table = "mappings"
    fields = ['id_driver', 'id_vehicle', 'flag_status']
