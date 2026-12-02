# Simulates cybersecurity incidents to determine staffing needs

import random
import matplotlib.pyplot as plt

# Simulation settings
DAYS = 30                   # Number of days in each simulation
MIN_INCIDENTS = 1           # Minimum new incidents per day
MAX_INCIDENTS = 8           # Maximum new incidents per day
HOURS_PER_ANALYST = 6       # Productive investigation hours per day
TRIALS = 1000               # Number of simulations per staffing level
BACKLOG_LIMIT = 10          # Maximum acceptable average peak backlog
STAFFING_OPTIONS = [1, 2, 3, 4]  # Analyst staffing levels to test


# Incident types, severity, and estimated resolution hours
INCIDENT_TYPES = [
    {"type": "Suspicious Login", "severity": "Low", "hours": 1},
    {"type": "Phishing", "severity": "Medium", "hours": 2},
    {"type": "Malware", "severity": "High", "hours": 4},
    {"type": "Account Compromise", "severity": "High", "hours": 5},
    {"type": "Unauthorized Access", "severity": "Critical", "hours": 6}
]


# Assigns a numeric priority to each severity level.
SEVERITY_PRIORITY = {
    "Critical": 1,
    "High": 2,
    "Medium": 3,
    "Low": 4
}


# Generates random incoming incidents for each simulated day.
def generate_incidents():
    daily_incidents = []

    for day in range(DAYS):
        new_incidents = []
        incident_count = random.randint(MIN_INCIDENTS, MAX_INCIDENTS)

        for incident in range(incident_count):
            incident_type = random.choice(INCIDENT_TYPES)

            new_incidents.append({
                "type": incident_type["type"],
                "severity": incident_type["severity"],
                "remaining_hours": incident_type["hours"]
            })

        daily_incidents.append(new_incidents)

    return daily_incidents


# Returns the priority of an incident for sorting.
def get_priority(incident):
    return SEVERITY_PRIORITY[incident["severity"]]


# Simulates one 30-day period and returns the peak daily backlog.
def simulate_month(analysts, daily_incidents=None):
    backlog = []
    peak_backlog = 0

    if daily_incidents is None:
        daily_incidents = generate_incidents()

    for day in range(DAYS):

        # Add new incidents to the existing backlog.
        for incident in daily_incidents[day]:
            backlog.append(incident.copy())

        # Process higher severity incidents first.
        backlog.sort(key=get_priority)

        # Calculate available investigation hours.
        available_hours = analysts * HOURS_PER_ANALYST

        # Work through the incident backlog.
        while available_hours > 0 and len(backlog) > 0:

            incident = backlog[0]

            if incident["remaining_hours"] <= available_hours:
                available_hours -= incident["remaining_hours"]
                backlog.pop(0)

            else:
                incident["remaining_hours"] -= available_hours
                available_hours = 0

        # Record the highest end-of-day backlog.
        if len(backlog) > peak_backlog:
            peak_backlog = len(backlog)

    return peak_backlog


# Runs multiple simulations and calculates the average peak backlog
# for each staffing level.
def compare_staffing():
    totals = {}

    # Initialize the total backlog for each staffing level.
    for analysts in STAFFING_OPTIONS:
        totals[analysts] = 0

    # Run the simulations.
    for trial in range(TRIALS):

        # Generate the same incoming incidents for each staffing level.
        daily_incidents = generate_incidents()

        for analysts in STAFFING_OPTIONS:
            peak_backlog = simulate_month(analysts, daily_incidents)
            totals[analysts] += peak_backlog

    # Calculate the average peak backlog for each staffing level.
    averages = {}

    for analysts in STAFFING_OPTIONS:
        averages[analysts] = totals[analysts] / TRIALS

    return averages


# Compares staffing levels and recommends the minimum number
# of analysts needed to meet the backlog target.
def run_simulation():
    print("\n=== 30-Day Staffing Simulation ===")

    print("\nSimulating", TRIALS, "months for each staffing level...")
    print("Maximum acceptable average peak backlog:", BACKLOG_LIMIT)

    averages = compare_staffing()

    print("\nAnalysts    Daily Hours    Avg Peak Backlog")
    print("-------------------------------------------")

    recommended = 0

    for analysts in STAFFING_OPTIONS:
        average = averages[analysts]
        daily_hours = analysts * HOURS_PER_ANALYST

        print(f"{analysts:<12}{daily_hours:<15}{average:.2f}")

        # Recommend the fewest analysts that meet the backlog target.
        if average <= BACKLOG_LIMIT and recommended == 0:
            recommended = analysts

    print("\n=== Staffing Recommendation ===")

    if recommended == 0:
        print("None of the tested staffing levels met the backlog target.")
        print("Consider testing additional analysts.")

    else:
        print("Recommended number of analysts:", recommended)
        print("Average peak backlog:", round(averages[recommended], 2))
        print("This is the lowest staffing level that meets the target.")

    show_simulation_chart(averages)




# Creates a chart comparing analyst staffing levels.
def show_simulation_chart(averages):
    analysts = list(averages.keys())
    backlogs = list(averages.values())

    # Color each bar based on whether it meets the target.
    colors = []

    for backlog in backlogs:
        if backlog <= BACKLOG_LIMIT:
            colors.append("seagreen")
        else:
            colors.append("steelblue")

    plt.figure(figsize=(10, 6))
    plt.bar(analysts, backlogs, color=colors)

    # Display the acceptable backlog limit.
    plt.axhline(
        y=BACKLOG_LIMIT,
        color="red",
        linestyle="--",
        label="Backlog Target: " + str(BACKLOG_LIMIT)
    )

    # Display the average backlog above each bar.
    for i in range(len(analysts)):
        plt.text(
            analysts[i],
            backlogs[i] + 1,
            str(round(backlogs[i], 2)),
            ha="center"
        )

    plt.title(
        "Average Peak Incident Backlog by Staffing Level\n"
        + str(TRIALS) + " Simulated "
        + str(DAYS) + "-Day Periods per Staffing Level"
    )

    plt.xlabel("Number of Security Analysts")
    plt.ylabel("Average Peak Unresolved Incidents")
    plt.xticks(analysts)
    plt.ylim(0, max(max(backlogs), BACKLOG_LIMIT) * 1.15)
    plt.grid(axis="y", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("simulation_results.png", dpi=150)
    plt.show()
    plt.close()

    print("\nSimulation chart saved successfully.")
    print("Saved: simulation_results.png")

