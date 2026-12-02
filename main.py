
import incidents
import reports
import simulation


# Displays the application menu.
def show_menu():
    print("\n======================================")
    print("      Sentinel Security Services")
    print("      Cybersecurity Incident Tracker")
    print("======================================")
    print("1. View All Incidents")
    print("2. Report or Update an Incident")
    print("3. Close an Incident")
    print("4. View Incident Statistics")
    print("5. Run 30-Day Staffing Simulation")
    print("6. Display Incident Activity Charts")
    print("7. Save and Exit")
    print("======================================")


# Loads saved data and runs the application menu.
def main():
    incidents.load_incidents()
    incidents.load_activities()

    print("\nIncident records loaded successfully.")

    while True:
        show_menu()
        choice = input("Select a menu option (1-7): ").strip()

        if choice == "7":
            incidents.save_incidents()
            incidents.save_activities()

            print("\nIncidents and activities saved successfully.")
            print("Thank you for using Sentinel Security Services.")
            break

        elif choice == "1":
            incidents.view_incidents()

        elif choice == "2":
            incidents.report_incident()

        elif choice == "3":
            incidents.close_incident()

        elif choice == "4":
            reports.show_report()

        elif choice == "5":
            simulation.run_simulation()

        elif choice == "6":
            reports.show_charts()

        else:
            print("\nInvalid selection. Please enter a number from 1 to 7.")


main()

