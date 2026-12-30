"""DistributionHeader model — one row of the distribution_headers table."""

from app.models.base import BaseModel


class DistributionHeader(BaseModel):
    table = "distribution_headers"
    fields = ['code_distribution', 'id_client', 'id_city', 'id_driver', 'id_vehicle', 'id_status_distribution', 'qty', 'volume', 'distance', 'date_order', 'date_delivery', 'comments']
