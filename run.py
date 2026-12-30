"""
DistroTrack entry point.

Run the project with:
    python run.py
Then open http://127.0.0.1:5000 in your browser.
"""

from app import create_app
from app.config import Config

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=True)
