"""ClientController — API actions for Client records."""

from app.controllers.base_controller import BaseController
from app.models.client import Client


class ClientController(BaseController):
    model = Client
