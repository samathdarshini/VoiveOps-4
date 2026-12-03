
from database import get_connection


def check_stock(part_name):

    connection = get_connection()

    part = connection.execute(
        "SELECT * FROM inventory WHERE part_name = ?",
        (part_name.lower(),)
    ).fetchone()

    connection.close()

    if part is None:
        return {
            "found": False,
            "message": "Spare part not found"
        }

    return {
        "found": True,
        "part_name": part["part_name"],
        "quantity": part["quantity"]
    }


def update_stock(part_name, new_quantity):

    if new_quantity < 0:
        return False

    connection = get_connection()

    result = connection.execute(
        "UPDATE inventory SET quantity = ? WHERE part_name = ?",
        (new_quantity, part_name.lower())
    )

    connection.commit()
    connection.close()

    return result.rowcount > 0
