-- SQLite schema matching The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb.
-- The notebook creates/rebuilds and populates these tables from the cleaned CSV.
CREATE TABLE IF NOT EXISTS connectivity_observations (
    Record_ID TEXT PRIMARY KEY,
    Observation_Date TEXT NOT NULL,
    District TEXT NOT NULL,
    Mandal TEXT,
    Location TEXT,
    Area_Type TEXT,
    Network_Provider TEXT,
    Network_Type TEXT,
    Signal_Strength_dBm REAL,
    Download_Speed_Mbps REAL,
    Upload_Speed_Mbps REAL,
    Latency_ms REAL,
    Packet_Loss_pct REAL,
    Outage_Duration_Min REAL,
    Network_Available TEXT,
    Power_Cut TEXT,
    Devices_Observed REAL,
    Active_Users REAL,
    Primary_Internet_Use TEXT,
    Connection_Quality TEXT,
    Digital_Access_Issue TEXT,
    Estimated_Unconnected_Households REAL,
    Latency_Data_Status TEXT
);
CREATE INDEX IF NOT EXISTS idx_obs_date ON connectivity_observations(Observation_Date);
CREATE INDEX IF NOT EXISTS idx_obs_district ON connectivity_observations(District);
CREATE INDEX IF NOT EXISTS idx_obs_area ON connectivity_observations(Area_Type);
CREATE INDEX IF NOT EXISTS idx_obs_technology ON connectivity_observations(Network_Type);

CREATE TABLE IF NOT EXISTS daily_summary (
    Observation_Date TEXT PRIMARY KEY,
    Record_Count REAL NOT NULL,
    Mean_Download_Speed_Mbps REAL,
    Availability_Rate_pct REAL,
    Digital_Access_Issue_Rate_pct REAL
);

CREATE TABLE IF NOT EXISTS district_summary (
    District TEXT PRIMARY KEY,
    Record_Count REAL NOT NULL,
    Availability_Rate REAL,
    Mean_Download_Speed_Mbps REAL,
    Mean_Upload_Speed_Mbps REAL,
    Mean_Latency_ms REAL,
    Mean_Packet_Loss_pct REAL,
    Mean_Outage_Duration_Min REAL,
    Digital_Access_Issue_Rate REAL,
    Mean_Estimated_Unconnected_Households_per_record REAL
);
