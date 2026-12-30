"""Web routes — pages a person opens in the browser."""

import os

from flask import Blueprint, send_from_directory

web = Blueprint("web", __name__)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VIEWS = os.path.join(PROJECT_ROOT, "resources", "views")


@web.route("/")
def dashboard():
    """Show the DistroTrack dashboard page."""
    return send_from_directory(VIEWS, "dashboard.html")
