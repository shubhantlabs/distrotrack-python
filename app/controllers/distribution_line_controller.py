"""DistributionLineController — API actions for DistributionLine records."""

from app.controllers.base_controller import BaseController
from app.models.distribution_line import DistributionLine


class DistributionLineController(BaseController):
    model = DistributionLine
