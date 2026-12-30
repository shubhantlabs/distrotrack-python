"""DistroTrack application factory.

Creates the Flask app, prepares the database, loads demo data
on first run, and connects the web + API routes.
"""

import os

from flask import Flask

from app.database import init_database
from app.routes.api import api
from app.routes.web import web


def create_app():
    app = Flask(
        __name__,
        static_folder=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public"),
        static_url_path="/static",
    )
    init_database()

    from database.seeders.demo_data import seed_demo_data

    seed_demo_data()

    app.register_blueprint(web)
    app.register_blueprint(api)
    return app
