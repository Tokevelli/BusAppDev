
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


# Determines the date range of recorded incident activities.
def get_date_range():
    dates = []

    for activity in incidents.activities:
        dates.append(activity["date"])

    dates.sort()

    return dates[0] + " to " + dates[-1]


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

    print("Reporting period:", get_date_range())

    print("\n--- Activity Summary ---")
    print("Total incident closures:", total_closures)
    print("Clients with closed incidents:", total_clients)
    print("Average closures per client:", round(average_closures, 2))

    print("\n--- Highest Closure Volume ---")
    print("Client:", top_client)
    print("Incident closures:", highest_total)

    print("\n--- Closures by Client ---")

    for client in client_totals:
        print(client + ":", client_totals[client])

    print("\n--- End of Report ---")


# Creates and saves charts based on incident closure activities.
def show_charts():
    if len(incidents.activities) == 0:
        print("No incident activities available to chart.")
        return

    client_totals = group_by_client()
    daily_totals = group_by_date()
    date_range = get_date_range()

    print("\nGenerating incident activity charts...")

    # Horizontal bar chart: Incident closures by client.
    plt.figure(figsize=(10, 6))

    plt.barh(
        list(client_totals.keys()),
        list(client_totals.values()),
        color="steelblue"
    )

    plt.title("Incident Closures by Client\n" + date_range)
    plt.xlabel("Number of Incident Closures")
    plt.ylabel("Client Business")

    # Display the closure count beside each bar.
    position = 0

    for client in client_totals:
        plt.text(
            client_totals[client] + 0.1,
            position,
            str(client_totals[client]),
            va="center"
        )

        position += 1

    plt.xlim(0, max(client_totals.values()) + 2)
    plt.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    plt.savefig("closures_by_client.png", dpi=150)
    plt.show()
    plt.close()

    # Sort dates into chronological order.
    dates = sorted(daily_totals.keys())
    closure_counts = []

    for activity_date in dates:
        closure_counts.append(daily_totals[activity_date])

    # Line chart: Incident closures by day.
    plt.figure(figsize=(10, 6))

    plt.plot(
        dates,
        closure_counts,
        marker="o",
        color="steelblue",
        linewidth=2
    )

    plt.title("Incident Closures by Day\n" + date_range)
    plt.xlabel("Date")
    plt.ylabel("Number of Incident Closures")

    # Display the closure count above each point.
    for i in range(len(dates)):
        plt.text(
            dates[i],
            closure_counts[i] + 0.15,
            str(closure_counts[i]),
            ha="center"
        )

    plt.ylim(0, max(closure_counts) + 1)
    plt.xticks(rotation=30, ha="right")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("closures_by_day.png", dpi=150)
    plt.show()
    plt.close()

    print("\nCharts generated and saved successfully.")
    print("Saved: closures_by_client.png")
    print("Saved: closures_by_day.png")

