"""TruckCategoryController — API actions for TruckCategory records."""

from app.controllers.base_controller import BaseController
from app.models.truck_category import TruckCategory


class TruckCategoryController(BaseController):
    model = TruckCategory
