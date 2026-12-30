"""DistributionLine model — one row of the distribution_lines table."""

from app.models.base import BaseModel


class DistributionLine(BaseModel):
    table = "distribution_lines"
    fields = ['id_distribution_header', 'num_bl', 'name_delivery', 'qty_line', 'volume_line', 'line_order']
