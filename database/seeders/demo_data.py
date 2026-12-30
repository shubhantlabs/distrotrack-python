"""Demo data so DistroTrack can be shown immediately after setup."""

from app.models import City, Client, DistributionHeader, Driver, VehicleFleet


def seed_demo_data():
    """Insert sample rows only when the database is still empty."""
    if City.all():
        return

    pune = City.create({"city": "Pune"})
    mumbai = City.create({"city": "Mumbai"})
    City.create({"city": "Nashik"})

    client = Client.create(
        {"code_client": "CL-01", "name_client": "Sharma Traders", "id_city": pune["id"]}
    )
    Client.create(
        {"code_client": "CL-02", "name_client": "FreshMart Retail", "id_city": mumbai["id"]}
    )

    driver = Driver.create(
        {
            "firstname": "Ramesh",
            "lastname": "Patil",
            "num_permit_to_drive": "MH1220150012345",
            "n_tel": "9822011111",
        }
    )
    Driver.create(
        {
            "firstname": "Suresh",
            "lastname": "Yadav",
            "num_permit_to_drive": "MH1420160023456",
            "n_tel": "9822022222",
        }
    )

    truck = VehicleFleet.create(
        {"marque_vehicule": "Tata", "model_vehical": "407", "register": "MH-12-AB-4521"}
    )
    VehicleFleet.create(
        {
            "marque_vehicule": "Ashok Leyland",
            "model_vehical": "Dost",
            "register": "MH-14-CD-7789",
        }
    )

    DistributionHeader.create(
        {
            "code_distribution": "DST-1001",
            "id_client": client["id"],
            "id_city": pune["id"],
            "id_driver": driver["id"],
            "id_vehicle": truck["id"],
            "qty": 120,
            "date_order": "2026-12-30",
        }
    )
