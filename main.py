import simulation
import incidents
import reports


# Lists the menu options.
def show_menu():
    print("\n=== Sentinel Security Services ===")
    print("1. View All Incidents")
    print("2. Report New Incident")
    print("3. Close an Incident")
    print("4. View Incident Statistics")
    print("5. Run 30-Day Simulation")
    print("6. Display Charts")
    print("7. Save and Exit")


# Keeps the menu running until the user selects option 7.
def main():
    incidents.load_incidents()
    incidents.load_activities()

    while True:
        show_menu()
        choice = input("Select an option: ")

        if choice == "7":
            incidents.save_incidents()
            incidents.save_activities()
            print("Incidents and activities saved successfully.")
            print("Exiting Sentinel Security Services.")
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
            print("Invalid option. Please choose 1-7.")


main()

