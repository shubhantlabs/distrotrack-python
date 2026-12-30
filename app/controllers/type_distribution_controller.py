"""TypeDistributionController — API actions for TypeDistribution records."""

from app.controllers.base_controller import BaseController
from app.models.type_distribution import TypeDistribution


class TypeDistributionController(BaseController):
    model = TypeDistribution
