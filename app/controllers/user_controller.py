"""UserController — API actions for User records."""

from app.controllers.base_controller import BaseController
from app.models.user import User


class UserController(BaseController):
    model = User
