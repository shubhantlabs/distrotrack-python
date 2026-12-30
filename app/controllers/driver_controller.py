"""DriverController — API actions for Driver records."""

from app.controllers.base_controller import BaseController
from app.models.driver import Driver


class DriverController(BaseController):
    model = Driver
