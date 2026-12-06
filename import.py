import csv
import sqlite3

# Helper function to safely convert to float
def to_float(val):
    try:
        return float(val)
    except (ValueError, TypeError):
        return None

# Connect to SQLite database (creates file if not exists)
conn = sqlite3.connect("orbits.db")
cur = conn.cursor()

# Drop table if it exists and create a new one
cur.execute("DROP TABLE IF EXISTS objects")

# Define table columns (match your CSV headers)
cur.execute("""
CREATE TABLE objects (
    "Object Name" TEXT,
    "Object Classification" TEXT,
    "Epoch (TDB)" REAL,
    "Orbit Axis (AU)" REAL,
    "Orbit Eccentricity" REAL,
    "Orbit Inclination (deg)" REAL,
    "Perihelion Argument (deg)" REAL,
    "Node Longitude (deg)" REAL,
    "Mean Anomoly (deg)" REAL,
    "Perihelion Distance (AU)" REAL,
    "Aphelion Distance (AU)" REAL,
    "Orbital Period (yr)" REAL,
    "Minimum Orbit Intersection Distance (AU)" REAL,
    "Orbital Reference" TEXT,
    "Asteroid Magnitude" REAL
)
""")

# Open the CSV and insert rows
with open("orbits.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        cur.execute("""
        INSERT INTO objects VALUES (
            :Object_Name, :Object_Classification, :Epoch, :Orbit_Axis, :Orbit_Eccentricity,
            :Orbit_Inclination, :Perihelion_Argument, :Node_Longitude, :Mean_Anomoly,
            :Perihelion_Distance, :Aphelion_Distance, :Orbital_Period,
            :Minimum_Orbit_Intersection_Distance, :Orbital_Reference, :Asteroid_Magnitude
        )
        """, {
            "Object_Name": row["Object Name"],
            "Object_Classification": row["Object Classification"],
            "Epoch": to_float(row["Epoch (TDB)"]),
            "Orbit_Axis": to_float(row["Orbit Axis (AU)"]),
            "Orbit_Eccentricity": to_float(row["Orbit Eccentricity"]),
            "Orbit_Inclination": to_float(row["Orbit Inclination (deg)"]),
            "Perihelion_Argument": to_float(row["Perihelion Argument (deg)"]),
            "Node_Longitude": to_float(row["Node Longitude (deg)"]),
            "Mean_Anomoly": to_float(row["Mean Anomoly (deg)"]),
            "Perihelion_Distance": to_float(row["Perihelion Distance (AU)"]),
            "Aphelion_Distance": to_float(row["Aphelion Distance (AU)"]),
            "Orbital_Period": to_float(row["Orbital Period (yr)"]),
            "Minimum_Orbit_Intersection_Distance": to_float(row["Minimum Orbit Intersection Distance (AU)"]),
            "Orbital_Reference": row["Orbital Reference"],
            "Asteroid_Magnitude": to_float(row["Asteroid Magnitude"])
        })

# Commit and close
conn.commit()
conn.close()

print("Database created successfully!")
