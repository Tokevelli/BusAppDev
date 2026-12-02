# Optional read-only management dashboard for Sentinel Security Services.
import streamlit as st
import matplotlib.pyplot as plt
import incidents
import reports
import simulation

st.set_page_config(page_title="Sentinel Security Services", page_icon="🛡️", layout="wide")

# Reload saved records on each dashboard refresh without duplicating activities.
incidents.incidents.clear()
incidents.activities.clear()
incidents.load_incidents()
incidents.load_activities()

st.title("Sentinel Security Services")
st.caption("Security Operations Dashboard | Fictional demonstration data")
st.sidebar.header("Incident filters")
st.sidebar.button("Refresh saved records")
st.sidebar.caption("Save and exit the CLI before refreshing. This dashboard does not modify CSV files.")

# Count current incident statuses and collect available client names.
open_count = 0
closed_count = 0
clients = []
for incident_id in incidents.incidents:
    incident = incidents.incidents[incident_id]
    if incident["status"] == "Open":
        open_count += 1
    elif incident["status"] == "Closed":
        closed_count += 1
    if incident["client"] not in clients:
        clients.append(incident["client"])
clients.sort()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total incidents", len(incidents.incidents))
col2.metric("Open incidents", open_count)
col3.metric("Closed incidents", closed_count)
col4.metric("Closure transactions", len(incidents.activities))

# Filter the incident table without changing the underlying records.
selected_clients = st.sidebar.multiselect("Clients", clients, default=clients)
selected_severities = st.sidebar.multiselect("Severity", ["Critical", "High", "Medium", "Low"], default=["Critical", "High", "Medium", "Low"])
selected_statuses = st.sidebar.multiselect("Status", ["Open", "Closed"], default=["Open", "Closed"])
search = st.sidebar.text_input("Search ID, client or incident type").strip().lower()

st.header("Incident register")
rows = []
for incident_id in incidents.incidents:
    incident = incidents.incidents[incident_id]
    search_text = str(incident_id) + " " + incident["client"] + " " + incident["type"]
    if incident["client"] in selected_clients and incident["severity"] in selected_severities and incident["status"] in selected_statuses:
        if search in search_text.lower():
            rows.append({"ID": incident_id, "Client": incident["client"], "Type": incident["type"], "Severity": incident["severity"], "Status": incident["status"]})
st.caption(str(len(rows)) + " matching incidents. Summary metrics and reports show all saved records.")
if len(rows) > 0:
    st.dataframe(rows, hide_index=True)
else:
    st.info("No incidents match the selected filters.")

# Reuse the existing report grouping functions to draw live charts.
st.header("Incident activity reports")
if len(incidents.activities) > 0:
    client_totals = reports.group_by_client()
    daily_totals = reports.group_by_date()
    st.caption("Reporting period: " + reports.get_date_range())
    st.write("Average closures per active client:", round(len(incidents.activities) / len(client_totals), 2))
    left, right = st.columns(2)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(list(client_totals.keys()), list(client_totals.values()), color="steelblue")
    ax.set_title("Incident closures by client")
    ax.set_xlabel("Number of closures")
    fig.tight_layout()
    left.pyplot(fig)
    plt.close(fig)

    dates = sorted(daily_totals.keys())
    counts = []
    for day in dates:
        counts.append(daily_totals[day])
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(dates, counts, marker="o", color="steelblue")
    ax.set_title("Incident closures by recorded date")
    ax.set_xlabel("Date")
    ax.set_ylabel("Number of closures")
    ax.tick_params(axis="x", labelrotation=45)
    fig.tight_layout()
    right.pyplot(fig)
    plt.close(fig)
else:
    st.info("No closure transactions have been recorded.")

# Run the existing simulation only when requested and retain its results.
st.header("30-day staffing simulation")
st.write("Compare one to four analysts against a target of 10 average peak unresolved incidents.")
if st.button("Run staffing simulation", type="primary"):
    with st.spinner("Running staffing simulations..."):
        st.session_state["staffing_results"] = simulation.compare_staffing()

if "staffing_results" in st.session_state:
    averages = st.session_state["staffing_results"]
    recommended = 0
    colors = []
    for analysts in simulation.STAFFING_OPTIONS:
        if averages[analysts] <= simulation.BACKLOG_LIMIT:
            colors.append("seagreen")
            if recommended == 0:
                recommended = analysts
        else:
            colors.append("steelblue")
    if recommended > 0:
        st.success("Recommended staffing: " + str(recommended) + " analysts")
        st.metric("Average peak backlog", round(averages[recommended], 2))
        st.write("Daily investigation capacity:", recommended * simulation.HOURS_PER_ANALYST, "hours")
    else:
        st.warning("No tested staffing level met the target.")
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(list(averages.keys()), list(averages.values()), color=colors)
    ax.axhline(simulation.BACKLOG_LIMIT, color="red", linestyle="--", label="Backlog target")
    ax.set_xticks(simulation.STAFFING_OPTIONS)
    ax.set_xlabel("Number of analysts")
    ax.set_ylabel("Average peak unresolved incidents")
    ax.set_title("Staffing comparison: 1,000 simulated months per level")
    ax.legend()
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    st.caption("Results vary with random arrivals. Meeting the average target does not guarantee every month meets it.")

