"""StatusDistributionController — API actions for StatusDistribution records."""

from app.controllers.base_controller import BaseController
from app.models.status_distribution import StatusDistribution


class StatusDistributionController(BaseController):
    model = StatusDistribution
