"""DistributionHeaderController — API actions for DistributionHeader records."""

from app.controllers.base_controller import BaseController
from app.models.distribution_header import DistributionHeader


class DistributionHeaderController(BaseController):
    model = DistributionHeader
