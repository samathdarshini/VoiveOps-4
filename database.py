
import sqlite3
from pathlib import Path


# Database file location
project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data"
database_file = data_folder / "factory.db"


def get_connection():

    data_folder.mkdir(exist_ok=True)

    connection = sqlite3.connect(database_file)
    connection.row_factory = sqlite3.Row

    return connection


def create_tables():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS machines (
            machine_id TEXT PRIMARY KEY,
            machine_name TEXT
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            part_name TEXT PRIMARY KEY,
            quantity INTEGER
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS machine_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_id TEXT,
            problem TEXT,
            reported_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_code TEXT,
            machine_id TEXT,
            problem TEXT,
            status TEXT DEFAULT 'Open',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Add sample machines
    connection.execute(
        "INSERT OR IGNORE INTO machines VALUES (?, ?)",
        ("M101", "Motor Machine")
    )

    connection.execute(
        "INSERT OR IGNORE INTO machines VALUES (?, ?)",
        ("M102", "Cooling Machine")
    )

    connection.execute(
        "INSERT OR IGNORE INTO machines VALUES (?, ?)",
        ("M103", "Packing Machine")
    )

    # Add sample spare parts
    connection.execute(
        "INSERT OR IGNORE INTO inventory VALUES (?, ?)",
        ("motor relay", 12)
    )

    connection.execute(
        "INSERT OR IGNORE INTO inventory VALUES (?, ?)",
        ("cooling fan", 0)
    )

    connection.execute(
        "INSERT OR IGNORE INTO inventory VALUES (?, ?)",
        ("bearing", 8)
    )

    # Add one old problem for testing
    connection.execute("""
        INSERT INTO machine_history (machine_id, problem)
        SELECT 'M101', 'Motor overheating'
        WHERE NOT EXISTS (
            SELECT 1 FROM machine_history
            WHERE machine_id = 'M101'
        )
    """)

    connection.commit()
    connection.close()


def get_machine(machine_id):

    connection = get_connection()

    machine = connection.execute(
        "SELECT * FROM machines WHERE machine_id = ?",
        (machine_id,)
    ).fetchone()

    connection.close()

    return machine
