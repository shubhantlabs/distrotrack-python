"""TypeDistribution model — one row of the type_distributions table."""

from app.models.base import BaseModel


class TypeDistribution(BaseModel):
    table = "type_distributions"
    fields = ['type_distribution']
