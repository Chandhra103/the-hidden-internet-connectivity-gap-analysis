-- Optional MySQL 8 schema. The included, reproducible project database is SQLite.
CREATE DATABASE IF NOT EXISTS hidden_internet CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE hidden_internet;

CREATE TABLE IF NOT EXISTS connectivity_observations (
    Record_ID VARCHAR(64) NOT NULL PRIMARY KEY,
    Observation_Date DATE NOT NULL,
    District VARCHAR(128) NOT NULL,
    Mandal VARCHAR(128),
    Location VARCHAR(255),
    Area_Type VARCHAR(32),
    Network_Provider VARCHAR(128),
    Network_Type VARCHAR(32),
    Signal_Strength_dBm DECIMAL(8,2),
    Download_Speed_Mbps DECIMAL(12,3),
    Upload_Speed_Mbps DECIMAL(12,3),
    Latency_ms DECIMAL(12,3) NULL,
    Packet_Loss_pct DECIMAL(8,3),
    Outage_Duration_Min DECIMAL(12,3),
    Network_Available VARCHAR(8),
    Power_Cut VARCHAR(8),
    Devices_Observed INT,
    Active_Users INT,
    Primary_Internet_Use VARCHAR(128),
    Connection_Quality VARCHAR(32),
    Digital_Access_Issue VARCHAR(8),
    Estimated_Unconnected_Households INT,
    Latency_Data_Status VARCHAR(64),
    INDEX idx_observations_date (Observation_Date),
    INDEX idx_observations_district (District),
    INDEX idx_observations_area (Area_Type),
    INDEX idx_observations_technology (Network_Type)
);

CREATE TABLE IF NOT EXISTS daily_summary (
    Observation_Date DATE NOT NULL PRIMARY KEY,
    Record_Count INT NOT NULL,
    Availability_Rate DECIMAL(8,5),
    Mean_Download_Speed_Mbps DECIMAL(12,3),
    Mean_Upload_Speed_Mbps DECIMAL(12,3),
    Mean_Latency_ms DECIMAL(12,3),
    Digital_Access_Issue_Rate DECIMAL(8,5)
);
