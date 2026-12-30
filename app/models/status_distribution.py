"""StatusDistribution model — one row of the status_distributions table."""

from app.models.base import BaseModel


class StatusDistribution(BaseModel):
    table = "status_distributions"
    fields = ['status_distribution']
