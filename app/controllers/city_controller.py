"""CityController — API actions for City records."""

from app.controllers.base_controller import BaseController
from app.models.city import City


class CityController(BaseController):
    model = City
