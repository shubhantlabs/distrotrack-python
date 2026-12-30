-- DistroTrack database tables
CREATE TABLE IF NOT EXISTS cities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code_client TEXT,
    name_client TEXT NOT NULL,
    id_city INTEGER,
    address TEXT
);

CREATE TABLE IF NOT EXISTS drivers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    firstname TEXT NOT NULL,
    lastname TEXT,
    num_cin TEXT,
    num_permit_to_drive TEXT,
    n_tel TEXT
);

CREATE TABLE IF NOT EXISTS truck_categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    truck_category TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS vehicle_fleets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    marque_vehicule TEXT,
    model_vehical TEXT,
    register TEXT NOT NULL,
    id_truck_category INTEGER,
    date_acquisition TEXT
);

CREATE TABLE IF NOT EXISTS type_distributions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type_distribution TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS status_distributions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    status_distribution TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS distribution_headers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code_distribution TEXT NOT NULL,
    id_client INTEGER,
    id_city INTEGER,
    id_driver INTEGER,
    id_vehicle INTEGER,
    id_status_distribution INTEGER,
    qty INTEGER DEFAULT 0,
    volume TEXT,
    distance TEXT,
    date_order TEXT,
    date_delivery TEXT,
    comments TEXT
);

CREATE TABLE IF NOT EXISTS distribution_lines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_distribution_header INTEGER,
    num_bl TEXT,
    name_delivery TEXT,
    qty_line INTEGER DEFAULT 0,
    volume_line TEXT,
    line_order INTEGER DEFAULT 1
);

CREATE TABLE IF NOT EXISTS mappings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_driver INTEGER,
    id_vehicle INTEGER,
    flag_status TEXT
);

CREATE TABLE IF NOT EXISTS roles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role_title TEXT NOT NULL,
    role_description TEXT
);

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    id_role INTEGER
);
