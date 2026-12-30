# 🚚 DistroTrack (Python)

Distribution tracking for trucks, drivers, clients and orders —
built with **Python (Flask) + SQLite**, with a responsive dashboard.

> The original PHP/Laravel version stays untouched at
> [shubhantlabs/distrotrack](https://github.com/shubhantlabs/distrotrack).
> This is the same project rebuilt in Python with the same structure.

## ✨ Features

- 📦 Distribution orders with status tracking
- 👨‍✈️ Drivers, 🚛 vehicle fleet, 🏢 clients, 🌆 cities
- 🔗 Driver–vehicle mapping, roles and users
- 📊 CSV export of orders (opens in Excel)
- 🖥️ Responsive dashboard (phone, tablet, desktop)
- 🌱 Demo data loads automatically on first run

## 🗂️ Project Structure

```
distrotrack-python/
├── run.py                  # Start the project: python run.py
├── requirements.txt        # Python packages
├── app/
│   ├── __init__.py         # App factory (creates the Flask app)
│   ├── config.py           # Settings
│   ├── database.py         # SQLite connection
│   ├── models/             # One file per table (city.py, driver.py, ...)
│   ├── controllers/        # One file per resource (driver_controller.py, ...)
│   ├── routes/
│   │   ├── web.py          # Browser pages
│   │   └── api.py          # JSON API endpoints
│   └── services/
│       └── export_service.py
├── database/
│   ├── schema.sql          # All tables
│   └── seeders/
│       └── demo_data.py    # Sample data
├── resources/
│   └── views/
│       └── dashboard.html  # Dashboard page
├── public/
│   ├── css/dashboard.css
│   ├── js/                 # dashboard.js + dashboard-data.js
│   └── images/
└── tests/
    └── test_api.py
```

## 🚀 Setup

```bash
git clone https://github.com/shubhantlabs/distrotrack-python.git
cd distrotrack-python
pip install -r requirements.txt
python run.py
```

Open http://127.0.0.1:5000 — dashboard ready, demo data loaded.

## 🔌 API

| Method | Endpoint | Work |
|---|---|---|
| GET | `/api/drivers` | List drivers |
| POST | `/api/drivers` | Add driver |
| GET | `/api/drivers/1` | One driver |
| PUT | `/api/drivers/1` | Update driver |
| DELETE | `/api/drivers/1` | Delete driver |
| GET | `/api/stats` | Dashboard numbers |
| GET | `/api/export` | Download orders CSV |

Same pattern for: `cities`, `clients`, `truck-categories`,
`vehicle-fleets`, `type-distributions`, `status-distributions`,
`distribution-headers`, `distribution-lines`, `mappings`,
`roles`, `users`.

Built by **Shubhant Labs**.
