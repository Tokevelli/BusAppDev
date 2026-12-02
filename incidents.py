
import csv
from datetime import date


# Stores incident records loaded from the CSV file.
incidents = {}


# Stores incident activity transactions.
activities = []


# Incident types and their assigned severity.
incident_types = {
    "1": {"type": "Suspicious Login", "severity": "Low"},
    "2": {"type": "Phishing", "severity": "Medium"},
    "3": {"type": "Malware", "severity": "High"},
    "4": {"type": "Account Compromise", "severity": "High"},
    "5": {"type": "Unauthorized Access", "severity": "Critical"}
}


# Loads incident records from incidents.csv.
def load_incidents():
    with open("incidents.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            incident_id = int(row["id"])

            incidents[incident_id] = {
                "client": row["client"],
                "type": row["type"],
                "severity": row["severity"],
                "status": row["status"]
            }


# Saves incident records to incidents.csv.
def save_incidents():
    with open("incidents.csv", "w", newline="") as file:
        fieldnames = ["id", "client", "type", "severity", "status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for incident_id in incidents:
            incident = incidents[incident_id]

            writer.writerow({
                "id": incident_id,
                "client": incident["client"],
                "type": incident["type"],
                "severity": incident["severity"],
                "status": incident["status"]
            })


# Loads previously recorded activities from activities.csv.
def load_activities():
    with open("activities.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            activities.append({
                "date": row["date"],
                "incident_id": int(row["incident_id"]),
                "client": row["client"],
                "action": row["action"]
            })


# Saves activity transactions to activities.csv.
def save_activities():
    with open("activities.csv", "w", newline="") as file:
        fieldnames = ["date", "incident_id", "client", "action"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for activity in activities:
            writer.writerow(activity)


# Displays all recorded security incidents.
def view_incidents():
    print("\n=== Recorded Security Incidents ===")

    if len(incidents) == 0:
        print("No security incidents have been recorded.")
        return

    for incident_id in incidents:
        incident = incidents[incident_id]

        print("\nIncident ID:", incident_id)
        print("Client:", incident["client"])
        print("Type:", incident["type"])
        print("Severity:", incident["severity"])
        print("Status:", incident["status"])


# Checks whether an incident ID is a valid positive whole number.
def valid_incident_id(incident_id):
    if incident_id == "":
        return False

    if len(incident_id) > 6:
        return False

    for character in incident_id:
        if character not in "0123456789":
            return False

    if int(incident_id) < 1:
        return False

    return True



# Matches a client name to an existing client regardless of case.
def normalize_client(client):
    client = client.strip()

    for incident_id in incidents:
        existing_client = incidents[incident_id]["client"]

        if client.lower() == existing_client.lower():
            return existing_client

    return client.title()


# Updates an incident to Closed and records the transaction.
def record_closure(incident_id):
    incidents[incident_id]["status"] = "Closed"

    activities.append({
        "date": str(date.today()),
        "incident_id": incident_id,
        "client": incidents[incident_id]["client"],
        "action": "Closed"
    })


# Adds a new security incident or updates an existing one.
def report_incident():
    print("\n=== Report or Update Incident ===")

    incident_id = input("Enter incident ID (1-999999): ").strip()

    # Validate the incident ID.
    if not valid_incident_id(incident_id):
        print("Invalid ID. Enter a whole number from 1 to 999999.")
        return

    incident_id = int(incident_id)

    # Update an existing incident.
    if incident_id in incidents:
        print("Incident already exists.")
        print("Client:", incidents[incident_id]["client"])
        print("Current status:", incidents[incident_id]["status"])

        new_status = input("Enter new status (Open/Closed): ")
        new_status = new_status.strip().capitalize()

        if new_status == "Closed":
            if incidents[incident_id]["status"] == "Closed":
                print("This incident is already closed.")
            else:
                record_closure(incident_id)
                print("Incident closed and activity recorded.")

        elif new_status == "Open":
            if incidents[incident_id]["status"] == "Open":
                print("This incident is already open.")
            else:
                incidents[incident_id]["status"] = "Open"
                print("Incident reopened successfully.")

        else:
            print("Invalid status. No changes made.")

    # Create a new incident.
    else:
        client = input("Enter client business name: ").strip()

        if client == "":
            print("Client name cannot be empty.")
            return

        # Make sure the client name contains letters.
        has_letter = False

        for character in client:
            if character.isalpha():
                has_letter = True

        if not has_letter:
            print("Invalid client name. Enter a valid business name.")
            return

        # Use consistent capitalization for client names.
        client = normalize_client(client)

        print("\nIncident Types:")

        for key in incident_types:
            print(key + ".", incident_types[key]["type"])

        type_choice = input("Select incident type (1-5): ").strip()

        if type_choice not in incident_types:
            print("Invalid incident type. No incident was created.")
            return

        incident_type = incident_types[type_choice]["type"]
        severity = incident_types[type_choice]["severity"]

        incidents[incident_id] = {
            "client": client,
            "type": incident_type,
            "severity": severity,
            "status": "Open"
        }

        print("\nNew incident added successfully.")
        print("Incident ID:", incident_id)
        print("Client:", client)
        print("Type:", incident_type)
        print("Severity:", severity)
        print("Status: Open")


# Closes an open incident and records the action as a transaction.
def close_incident():
    print("\n=== Close an Incident ===")

    incident_id = input("Enter incident ID to close: ").strip()

    if not valid_incident_id(incident_id):
        print("Invalid ID. Enter a whole number from 1 to 999999.")
        return

    incident_id = int(incident_id)

    if incident_id not in incidents:
        print("Incident not found. No changes made.")
        return

    if incidents[incident_id]["status"] == "Closed":
        print("This incident is already closed.")
        return

    record_closure(incident_id)

    print("\nIncident closed and activity recorded.")
    print("Incident ID:", incident_id)
    print("Client:", incidents[incident_id]["client"])
    print("Status: Closed")

