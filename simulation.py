
# Simulates cybersecurity incidents to determine staffing needs
# for Sentinel Security Services.

import random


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

