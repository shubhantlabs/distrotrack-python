"""RoleController — API actions for Role records."""

from app.controllers.base_controller import BaseController
from app.models.role import Role


class RoleController(BaseController):
    model = Role
