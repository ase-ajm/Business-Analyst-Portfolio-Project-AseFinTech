import sqlite3
import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "database", "asefintech.db")
os.makedirs(os.path.join(BASE_DIR, "..", "database"), exist_ok=True)

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS asefintech (
    employee_id TEXT PRIMARY KEY,
    hire_date TEXT,
    department TEXT,
    job_title TEXT,
    manager_id TEXT,
    onboarding_completion_pct INTEGER,
    training_score INTEGER,
    manager_check_in_count INTEGER,
    days_to_first_task INTEGER,
    peer_assigned TEXT,
    it_setup_delay_days INTEGER,
    probation_outcome TEXT
)
""")

DATA_DIR = os.path.join(BASE_DIR, "..", "data")

with open(os.path.join(DATA_DIR, "asefintech_new_hire.csv"), newline="") as f:
    for row in csv.DictReader(f):
        cursor.execute("INSERT OR IGNORE INTO asefintech VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                       (row["employee_id"], row["hire_date"], row["department"], row["job_title"],
                        row["manager_id"], row["onboarding_completion_pct"], row["training_score"],
                        row["manager_check_in_count"], row["days_to_first_task"], row["peer_assigned"],
                        row["it_setup_delay_days"], row["probation_outcome"]))

connection.commit()
connection.close()
print("Database setup complete")