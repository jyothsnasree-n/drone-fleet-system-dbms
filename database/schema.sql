-- DRONES TABLE
CREATE TABLE IF NOT EXISTS drones (
    drone_id TEXT PRIMARY KEY,
    model TEXT NOT NULL,
    manufacturer TEXT,
    max_flight_time INTEGER,
    max_payload REAL,
    status TEXT,
    last_service_date DATE,
    total_flight_hours INTEGER DEFAULT 0
);

-- MISSIONS TABLE
CREATE TABLE IF NOT EXISTS missions (
    mission_id INTEGER PRIMARY KEY AUTOINCREMENT,
    mission_type TEXT,
    start_time TEXT,
    end_time TEXT,
    origin_location TEXT,
    destination_location TEXT,
    priority_level TEXT,
    assigned_drone_id TEXT,
    FOREIGN KEY (assigned_drone_id) REFERENCES drones(drone_id)
);

-- BATTERY LOGS
CREATE TABLE IF NOT EXISTS battery_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    drone_id TEXT,
    battery_level INTEGER,
    timestamp TEXT,
    FOREIGN KEY (drone_id) REFERENCES drones(drone_id)
);

-- NO FLY ZONES
CREATE TABLE IF NOT EXISTS nofly_zones (
    zone_id INTEGER PRIMARY KEY AUTOINCREMENT,
    zone_name TEXT,
    latitude REAL,
    longitude REAL,
    radius REAL
);

-- COLLISION LOGS
CREATE TABLE IF NOT EXISTS collision_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    drone1_id TEXT,
    drone2_id TEXT,
    distance REAL,
    timestamp TEXT
);