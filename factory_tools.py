
from database import get_machine, get_connection
from inventory import check_stock
from tickets import create_ticket, get_machine_history


def get_machine_details(machine_id):

    machine = get_machine(machine_id.upper())

    if machine is None:
        return "Machine not found."

    return {
        "machine_id": machine["machine_id"],
        "machine_name": machine["machine_name"]
    }


def get_spare_part_details(part_name):

    result = check_stock(part_name.lower())

    if not result["found"]:
        return "Spare part not found."

    return {
        "part_name": result["part_name"],
        "available_quantity": result["quantity"]
    }


def get_previous_problems(machine_id):

    history = get_machine_history(machine_id.upper())

    if not history:
        return "No previous problems found."

    problems = []

    for item in history:
        problems.append(item["problem"])

    return problems


def report_machine_problem(machine_id, problem):

    ticket_code = create_ticket(
        machine_id.upper(),
        problem
    )

    if ticket_code is None:
        return "Invalid machine ID."

    return {
        "message": "Maintenance ticket created successfully.",
        "ticket_id": ticket_code,
        "machine_id": machine_id.upper(),
        "problem": problem
    }
