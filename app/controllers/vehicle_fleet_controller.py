"""VehicleFleetController — API actions for VehicleFleet records."""

from app.controllers.base_controller import BaseController
from app.models.vehicle_fleet import VehicleFleet


class VehicleFleetController(BaseController):
    model = VehicleFleet
