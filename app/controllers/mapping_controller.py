"""MappingController — API actions for Mapping records."""

from app.controllers.base_controller import BaseController
from app.models.mapping import Mapping


class MappingController(BaseController):
    model = Mapping
