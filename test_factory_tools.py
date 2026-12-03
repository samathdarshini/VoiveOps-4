
from factory_tools import (
    get_machine_details,
    get_spare_part_details,
    get_previous_problems,
    report_machine_problem
)


print("\n--- MACHINE DETAILS ---")
print(get_machine_details("M101"))


print("\n--- SPARE PART DETAILS ---")
print(get_spare_part_details("motor relay"))


print("\n--- MACHINE HISTORY ---")
print(get_previous_problems("M101"))


print("\n--- CREATE TICKET ---")
print(
    report_machine_problem(
        "M101",
        "Motor not working"
    )
)
