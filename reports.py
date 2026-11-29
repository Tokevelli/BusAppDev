
import matplotlib.pyplot as plt
import incidents


# Groups incident closures by client.
def group_by_client():
    client_totals = {}

    for activity in incidents.activities:
        client = activity["client"]

        if client in client_totals:
            client_totals[client] += 1
        else:
            client_totals[client] = 1

    return client_totals


# Groups incident closures by date.
def group_by_date():
    daily_totals = {}

    for activity in incidents.activities:
        activity_date = activity["date"]

        if activity_date in daily_totals:
            daily_totals[activity_date] += 1
        else:
            daily_totals[activity_date] = 1

    return daily_totals


# Displays a summary of recorded incident closure activities.
def show_report():
    print("\n=== Incident Activity Report ===")

    if len(incidents.activities) == 0:
        print("No incident activities have been recorded yet.")
        return

    total_closures = len(incidents.activities)
    client_totals = group_by_client()

    total_clients = len(client_totals)
    average_closures = total_closures / total_clients

    top_client = ""
    highest_total = 0

    for client in client_totals:
        if client_totals[client] > highest_total:
            highest_total = client_totals[client]
            top_client = client

    print("Total incidents closed:", total_closures)
    print("Clients with closed incidents:", total_clients)
    print("Average closures per client:", round(average_closures, 2))
    print("Most closures:", top_client, "(", highest_total, ")")

    print("\nClosures by Client:")

    for client in client_totals:
        print(client + ":", client_totals[client])


# Creates and saves charts based on incident closure activities.
def show_charts():
    if len(incidents.activities) == 0:
        print("No incident activities available to chart.")
        return

    client_totals = group_by_client()
    daily_totals = group_by_date()

    # Bar chart: Incident closures by client
    plt.figure(figsize=(10, 6))
    plt.bar(client_totals.keys(), client_totals.values())
    plt.title("Incident Closures by Client")
    plt.xlabel("Client")
    plt.ylabel("Number of Incident Closures")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig("closures_by_client.png")
    plt.show()
    plt.close()

    # Sort dates into chronological order
    dates = sorted(daily_totals.keys())
    closure_counts = []

    for activity_date in dates:
        closure_counts.append(daily_totals[activity_date])

    # Line chart: Incident closures by day
    plt.figure(figsize=(10, 6))
    plt.plot(dates, closure_counts, marker="o")
    plt.title("Incident Closures by Day")
    plt.xlabel("Date")
    plt.ylabel("Number of Incident Closures")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig("closures_by_day.png")
    plt.show()
    plt.close()

    print("Charts generated and saved successfully.")

