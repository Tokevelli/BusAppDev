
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
5. **Run 30-Day Simulation** - Simulates incident workload across four staffing levels and recommends the minimum number of analysts needed to meet the backlog target, and generates a results chart.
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
- `simulation.py` - Simulates cybersecurity incident workloads, compares staffing levels, and generates staffing recommendations.
- `simulation_results.png` - Bar chart comparing average peak incident backlogs across staffing levels.

## Charts

![Incident Closures by Client](closures_by_client.png)

This chart helps management identify which clients account for the most completed incident work, supporting decisions about analyst resource allocation.

![Incident Closures by Day](closures_by_day.png)

This chart shows changes in daily incident closure volume, helping management understand workload patterns and inform staffing decisions.


## Simulation

**Business Question:** How many security analysts are needed to keep the unresolved incident backlog at or below 10 incidents during a 30-day period?

**How It Works:** The simulation generates between 1 and 8 random cybersecurity incidents each day. Each incident is assigned a type, severity, and estimated resolution time ranging from 1 to 6 hours. Analysts prioritize incidents based on severity, and unfinished incidents carry over into the following day.

Each analyst has 6 productive investigation hours per day. The program simulates 1,000 randomly generated 30-day periods for each of four staffing levels, ranging from 1 to 4 analysts. Each staffing level receives the same incoming incidents within each trial to ensure a fair comparison.

**Measurement:** The simulation records the highest end-of-day unresolved incident backlog during each 30-day period and calculates the average peak backlog across all trials. A staffing level is considered acceptable if its average peak backlog is 10 incidents or fewer.

![Staffing Simulation Results](simulation_results.png)

**Recommendation:** Employ four security analysts. In one simulation run, three analysts produced an average peak backlog of 18.78 incidents, while four analysts reduced the average peak backlog to 6.25 incidents. Four analysts were the lowest tested staffing level that met the business objective.

**Trade-Offs:** Employing a fourth analyst increases staffing costs by approximately 33% compared to employing three equally paid analysts. However, the additional investigation capacity reduces the average peak backlog by approximately 67% in the example run and provides additional capacity for unexpected increases in incident volume.

**Assumptions and Limitations:** The simulation assumes that all incident types are equally likely, analysts have six productive investigation hours every day, and incident resolution times are fixed by incident type. In reality, incident complexity, employee availability, and incoming workloads may vary. The simulation also begins with an empty backlog. Meeting the average peak backlog target does not guarantee that the backlog will remain below 10 incidents in every individual month.

The results are based on fictional workloads for educational purposes rather than actual cybersecurity incident statistics. Results may vary slightly each time the simulation runs.


## Author
Joseph McClish

