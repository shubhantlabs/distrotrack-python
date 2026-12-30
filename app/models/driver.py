"""Driver model — one row of the drivers table."""

from app.models.base import BaseModel


class Driver(BaseModel):
    table = "drivers"
    fields = ['firstname', 'lastname', 'num_cin', 'num_permit_to_drive', 'n_tel']
