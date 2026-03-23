CREATE TABLE IF NOT EXISTS datasets (
    dataset_id INTEGER PRIMARY KEY AUTOINCREMENT,
    dataset_name TEXT NOT NULL,
    version INTEGER,
    dataset_hash TEXT,
    upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS data_dictionary (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dataset_name TEXT,
    version INTEGER,
    column_name TEXT,
    data_type TEXT,
    null_percentage REAL,
    unique_count INTEGER,
    sample_values TEXT,
    detected_category TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS change_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dataset_name TEXT,
    old_version INTEGER,
    new_version INTEGER,
    change_type TEXT,
    column_name TEXT,
    old_value TEXT,
    new_value TEXT,
    change_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS dashboard_dependencies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dashboard_name TEXT,
    column_name TEXT
);