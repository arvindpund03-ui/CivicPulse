import pandas as pd
import duckdb
from datetime import datetime

# CSV file path
file_path = r"C:\Users\DELL\Downloads\TB_tickets_Nov25_Oct26\TB_tickets_2025_11.csv"

# Read CSV
df = pd.read_csv(file_path)

# Count total rows
rows_read = len(df)

# Separate exact duplicate rows
duplicates = df[df.duplicated()].copy()
valid_data = df.drop_duplicates().copy()

# Count rows
rows_loaded = len(valid_data)
rows_set_aside = len(duplicates)

# Check row count rule
assert rows_read == rows_loaded + rows_set_aside

# Connect to DuckDB
con = duckdb.connect("civicpulse.duckdb")

# Load valid records
con.register("valid_data", valid_data)
con.execute("""
CREATE OR REPLACE TABLE tickets_2025_11 AS
SELECT * FROM valid_data
""")

# Keep duplicate records separately
con.register("duplicate_data", duplicates)
con.execute("""
CREATE OR REPLACE TABLE tickets_set_aside AS
SELECT * FROM duplicate_data
""")

# Create run log
con.execute("""
CREATE TABLE IF NOT EXISTS run_log (
    file_name VARCHAR,
    rows_read INTEGER,
    rows_loaded INTEGER,
    rows_set_aside INTEGER,
    run_timestamp TIMESTAMP
)
""")

# Insert run log entry
con.execute("""
INSERT INTO run_log VALUES (?, ?, ?, ?, ?)
""", [
    "TB_tickets_2025_11.csv",
    rows_read,
    rows_loaded,
    rows_set_aside,
    datetime.now()
])

print("Data loaded successfully!")
print("Rows Read:", rows_read)
print("Rows Loaded:", rows_loaded)
print("Rows Set Aside:", rows_set_aside)

con.close()