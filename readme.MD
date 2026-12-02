
# Sentinel Security Services

Cybersecurity Incident Tracker

## Business Problem

Sentinel Security Services is a small managed security service provider (MSSP) that monitors cybersecurity incidents for multiple business clients. The application allows security analysts to record incidents, track their severity and status, and maintain a history of incident closures.

The application also provides reports and charts to help management understand incident activity and make informed staffing decisions.

All client names and incident records are fictional and were created for educational purposes.

## Business Question

How many security analysts are needed to keep the unresolved incident backlog at or below 10 incidents during a 30-day period?

## How to Run

Before starting, make sure Python 3 and Git are installed on your computer.

1. Open a terminal and clone the repository:

   ```bash
   git clone https://github.com/Tokevelli/BusAppDev.git
   cd BusAppDev
   ```

2. Install Matplotlib:

   ```bash
   python -m pip install matplotlib
   ```

3. Run the application:

   ```bash
   python main.py
   ```

   On a Mac, use `python3` instead of `python` if necessary.

4. Choose an option from the application menu.

5. When viewing charts, close each chart window to continue using the application.

6. Select option 7 to save your changes and exit.

The required CSV files are included in the repository. No API keys or additional configuration are required.

## Menu Options

1. **View All Incidents** - Displays all recorded security incidents, including their ID, client, type, severity, and status.

2. **Report or Update an Incident** - Adds a new security incident or updates the status of an existing incident.

3. **Close an Incident** - Closes an open incident and records the closure as a transaction.

4. **View Incident Statistics** - Displays total incident closures, average closures per client, the client with the highest closure volume, and closure totals by client.

5. **Run 30-Day Staffing Simulation** - Compares four staffing levels and recommends the minimum number of analysts needed to meet the backlog target.

6. **Display Incident Activity Charts** - Generates and saves charts showing incident closures by client and date.

7. **Save and Exit** - Saves incident records and activity transactions to CSV files before closing the application.

## Files

- `main.py` - Contains the application menu and controls program execution.
- `incidents.py` - Manages incident records, activity transactions, input validation, and CSV loading and saving.
- `reports.py` - Groups incident activity data, calculates statistics, and generates charts.
- `simulation.py` - Simulates cybersecurity incident workloads, compares staffing levels, and generates a staffing recommendation.
- `incidents.csv` - Stores incident IDs, client names, incident types, severity levels, and statuses.
- `activities.csv` - Stores transaction dates, incident IDs, client names, and recorded closure actions.
- `closures_by_client.png` - Horizontal bar chart showing incident closures by client.
- `closures_by_day.png` - Line chart showing incident closures by date.
- `simulation_results.png` - Bar chart comparing average peak incident backlogs across staffing levels.
- `.gitignore` - Prevents unnecessary files and folders from being included in the repository.
- `README.md` - Provides project documentation and instructions for running the application.

## Charts

**Incident Closures by Client**

![Incident Closures by Client](closures_by_client.png)

This chart shows which clients account for the most completed incident work, helping management evaluate how analyst resources are being used across client businesses.

**Incident Closures by Day**

![Incident Closures by Day](closures_by_day.png)

This chart shows changes in daily incident closure volume on recorded activity dates, helping management identify patterns in completed incident work.

## Simulation

**Business Question**

How many security analysts are needed to keep the unresolved incident backlog at or below 10 incidents during a 30-day period?

**How It Works**

The simulation generates between 1 and 8 random cybersecurity incidents each day. Each incident is assigned a type, severity, and estimated resolution time ranging from 1 to 6 hours.

Analysts prioritize incidents based on severity, with critical incidents receiving the highest priority. Incidents that cannot be resolved within the available investigation hours carry over into the following day.

Each analyst has 6 productive investigation hours per day. The simulation compares staffing levels of 1, 2, 3, and 4 security analysts.

The program runs 1,000 simulated 30-day periods for each staffing level. Each staffing level receives the same incoming incidents within each trial to provide a fair comparison.

**Measuring Success**

The simulation records the highest end-of-day unresolved incident backlog during each 30-day period. It then calculates the average peak backlog across all 1,000 trials.

A staffing level meets the business objective if its average peak backlog is 10 incidents or fewer.

**Simulation Results**

![Staffing Simulation Results](simulation_results.png)

The chart compares the average peak backlog for each staffing level. The red dashed line represents the maximum acceptable average peak backlog of 10 incidents. Green bars represent staffing levels that meet the target.

**Recommendation**

Based on the simulation results, Sentinel Security Services should employ four security analysts. Four analysts provide 24 productive investigation hours per day and have consistently been the lowest tested staffing level to meet the backlog target during previous simulation runs.

**Trade-Offs**

Employing four analysts instead of three increases staffing costs by approximately 33%, assuming all analysts receive equal compensation. However, the additional investigation capacity reduces the unresolved incident backlog and provides greater capacity to handle increases in incident volume.

**Assumptions and Limitations**

- Between 1 and 8 new incidents occur each day.
- All five incident types are equally likely to occur.
- Each analyst provides 6 productive investigation hours per day.
- Analysts are available every day of the simulated period.
- Investigation hours are combined across all available analysts.
- Resolution times are fixed based on incident type.
- Each simulated period begins with an empty backlog.

Actual incident workloads, resolution times, and employee availability may vary. Meeting the average peak backlog target does not guarantee that the backlog will remain at or below 10 incidents during every individual simulated period.

The simulation uses fictional workloads rather than actual cybersecurity incident statistics. Results may vary slightly each time the simulation runs.

## Author

Joseph McClish

