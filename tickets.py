
from database import get_connection


def create_ticket(machine_id, problem):

    connection = get_connection()

    machine = connection.execute(
        "SELECT * FROM machines WHERE machine_id = ?",
        (machine_id.upper(),)
    ).fetchone()

    if machine is None:
        connection.close()
        return None

    cursor = connection.execute(
        """
        INSERT INTO tickets
        (machine_id, problem, status)
        VALUES (?, ?, ?)
        """,
        (machine_id.upper(), problem, "Open")
    )

    ticket_number = cursor.lastrowid
    ticket_code = "MT" + str(1000 + ticket_number)

    connection.execute(
        "UPDATE tickets SET ticket_code = ? WHERE id = ?",
        (ticket_code, ticket_number)
    )

    # Save this problem in machine history too
    connection.execute(
        """
        INSERT INTO machine_history (machine_id, problem)
        VALUES (?, ?)
        """,
        (machine_id.upper(), problem)
    )

    connection.commit()
    connection.close()

    return ticket_code


def get_machine_history(machine_id):

    connection = get_connection()

    history = connection.execute(
        """
        SELECT problem, reported_at
        FROM machine_history
        WHERE machine_id = ?
        ORDER BY id DESC
        """,
        (machine_id.upper(),)
    ).fetchall()

    connection.close()

    return history


def get_all_tickets():

    connection = get_connection()

    tickets = connection.execute(
        "SELECT * FROM tickets ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return tickets
