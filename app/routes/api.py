"""API routes — JSON endpoints for every resource.

Example:
    GET    /api/drivers        list drivers
    POST   /api/drivers        add a driver
    GET    /api/drivers/1      one driver
    PUT    /api/drivers/1      update a driver
    DELETE /api/drivers/1      delete a driver
"""

from flask import Blueprint, Response, jsonify

from app.controllers.city_controller import CityController
from app.controllers.client_controller import ClientController
from app.controllers.distribution_header_controller import (
    DistributionHeaderController,
)
from app.controllers.distribution_line_controller import (
    DistributionLineController,
)
from app.controllers.driver_controller import DriverController
from app.controllers.mapping_controller import MappingController
from app.controllers.role_controller import RoleController
from app.controllers.status_distribution_controller import (
    StatusDistributionController,
)
from app.controllers.truck_category_controller import TruckCategoryController
from app.controllers.type_distribution_controller import (
    TypeDistributionController,
)
from app.controllers.user_controller import UserController
from app.controllers.vehicle_fleet_controller import VehicleFleetController
from app.services.export_service import orders_to_csv

api = Blueprint("api", __name__, url_prefix="/api")

# Resource name in the URL -> controller that handles it
RESOURCES = {
    "cities": CityController,
    "clients": ClientController,
    "drivers": DriverController,
    "truck-categories": TruckCategoryController,
    "vehicle-fleets": VehicleFleetController,
    "type-distributions": TypeDistributionController,
    "status-distributions": StatusDistributionController,
    "distribution-headers": DistributionHeaderController,
    "distribution-lines": DistributionLineController,
    "mappings": MappingController,
    "roles": RoleController,
    "users": UserController,
}


def register_resource(name, controller):
    """Create the five standard CRUD routes for one resource."""
    api.add_url_rule(f"/{name}", f"{name}_index", controller.index, methods=["GET"])
    api.add_url_rule(f"/{name}", f"{name}_store", controller.store, methods=["POST"])
    api.add_url_rule(
        f"/{name}/<int:row_id>", f"{name}_show", controller.show, methods=["GET"]
    )
    api.add_url_rule(
        f"/{name}/<int:row_id>", f"{name}_update", controller.update, methods=["PUT"]
    )
    api.add_url_rule(
        f"/{name}/<int:row_id>",
        f"{name}_destroy",
        controller.destroy,
        methods=["DELETE"],
    )


for resource_name, resource_controller in RESOURCES.items():
    register_resource(resource_name, resource_controller)


@api.route("/stats")
def stats():
    """Dashboard numbers: orders, drivers, trucks, clients."""
    from app.models import Client, DistributionHeader, Driver, VehicleFleet

    return jsonify(
        {
            "orders": len(DistributionHeader.all()),
            "drivers": len(Driver.all()),
            "trucks": len(VehicleFleet.all()),
            "clients": len(Client.all()),
        }
    )


@api.route("/export")
def export():
    """Download distribution orders as a CSV file."""
    return Response(
        orders_to_csv(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=distrotrack.csv"},
    )
