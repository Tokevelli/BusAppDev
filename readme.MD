
# Sentinel Security Services
Cybersecurity Incident Tracker

## Business Problem
Sentinel Security Services is a small managed security service provider (MSSP) that monitors cybersecurity incidents for multiple business clients. The application allows security analysts to record incidents, track their severity and status, and maintain a history of incident closures.

## Business Question
How many security analysts are needed to keep the unresolved incident backlog at or below 10 incidents during a 30-day period?

## How to Run
1. Open the project folder in VS Code.
2. Make sure Python is installed.
3. Install Matplotlib using `python -m pip install matplotlib`.
4. Open the terminal and run `python main.py`.
5. Choose an option from the menu.
6. Select option 7 to save changes and exit.

## Menu Options
1. **View All Incidents** - Displays all recorded security incidents.
2. **Report New Incident** - Adds a new incident or updates the status of an existing incident.
3. **Close an Incident** - Closes an open incident and records the action in the activity history.
4. **View Incident Statistics** - Displays total incident closures, average closures per client, and closure totals by client.
5. **Run 30-Day Simulation** - Coming soon.
6. **Display Charts** - Generates and saves charts showing incident closures by client and date.
7. **Save and Exit** - Saves incident and activity records to CSV files before closing the program.


## Files
- `main.py` - Contains the application menu and controls program execution.
- `incidents.py` - Manages incident records, transactions, input validation, and CSV loading and saving.
- `reports.py` - Contains data grouping functions, statistical reporting, and Matplotlib chart generation.
- `incidents.csv` - Stores incident IDs, client names, incident types, severity levels, and statuses.
- `activities.csv` - Stores the date, incident ID, client, and action for recorded incident closures.
- `closures_by_client.png` - Bar chart showing incident closures by client.
- `closures_by_day.png` - Line chart showing incident closures by date.
- `README.md` - Explains the project and how to run it.


## Charts

![Incident Closures by Client](closures_by_client.png)

This chart helps management identify which clients account for the most completed incident work, supporting decisions about analyst resource allocation.

![Incident Closures by Day](closures_by_day.png)

This chart shows changes in daily incident closure volume, helping management understand workload patterns and inform staffing decisions.

## Author
Joseph McClish

