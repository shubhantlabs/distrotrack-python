"""VehicleFleet model — one row of the vehicle_fleets table."""

from app.models.base import BaseModel


class VehicleFleet(BaseModel):
    table = "vehicle_fleets"
    fields = ['marque_vehicule', 'model_vehical', 'register', 'id_truck_category', 'date_acquisition']
