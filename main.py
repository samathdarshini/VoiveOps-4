
from database import create_tables, get_machine
from inventory import check_stock
from tickets import create_ticket, get_machine_history, get_all_tickets
from knowledge_search import search_manual


def check_machine():

    machine_id = input("Enter machine ID: ").upper()

    machine = get_machine(machine_id)

    if machine:
        print("Machine:", machine["machine_name"])
    else:
        print("Machine not found")


def check_spare_parts():

    part_name = input("Enter part name: ").lower()

    result = check_stock(part_name)

    if result["found"]:
        print("Part:", result["part_name"])
        print("Available stock:", result["quantity"])
    else:
        print(result["message"])


def show_history():

    machine_id = input("Enter machine ID: ").upper()

    history = get_machine_history(machine_id)

    if not history:
        print("No previous problems found")
        return

    print("\nPrevious machine problems:")

    for item in history:
        print("-", item["problem"])
        print("  Reported:", item["reported_at"])


def create_maintenance_ticket():

    machine_id = input("Enter machine ID: ").upper()
    problem = input("Describe the problem: ")

    print("\nPlease check these details:")
    print("Machine:", machine_id)
    print("Problem:", problem)

    confirm = input("Create ticket? (yes/no): ").lower()

    if confirm != "yes":
        print("Ticket creation cancelled")
        return

    ticket_code = create_ticket(machine_id, problem)

    if ticket_code:
        print("\nTicket created successfully!")
        print("Ticket ID:", ticket_code)
    else:
        print("Invalid machine ID")


def search_company_manual():

    question = input("Enter your question: ")

    results = search_manual(question)

    if not results:
        print("No matching information found")
        return

    print("\nInformation from company manuals:")

    for result in results:
        print("\nSource:", result["source"])
        print("Page:", result["page"])
        print("Information:", result["content"])


def show_tickets():

    all_tickets = get_all_tickets()

    if not all_tickets:
        print("No tickets created yet")
        return

    print("\nMaintenance Tickets:")

    for ticket in all_tickets:
        print("\nTicket ID:", ticket["ticket_code"])
        print("Machine:", ticket["machine_id"])
        print("Problem:", ticket["problem"])
        print("Status:", ticket["status"])


def main():

    create_tables()

    while True:

        print("\n===== VOICEOPS SAATHI =====")
        print("1. Check Machine")
        print("2. Check Spare Parts")
        print("3. View Machine History")
        print("4. Create Maintenance Ticket")
        print("5. Search Company Manual")
        print("6. View All Tickets")
        print("7. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            check_machine()

        elif choice == "2":
            check_spare_parts()

        elif choice == "3":
            show_history()

        elif choice == "4":
            create_maintenance_ticket()

        elif choice == "5":
            search_company_manual()

        elif choice == "6":
            show_tickets()

        elif choice == "7":
            print("Thank you for using VoiceOps Saathi!")
            break

        else:
            print("Please enter a valid option")


if __name__ == "__main__":
    main()
