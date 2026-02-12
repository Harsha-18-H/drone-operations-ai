from tools.sheets import get_sheet
import pandas as pd


def detect_double_booking():
    missions = get_sheet("missions")

    # Convert dates safely
    missions["start_date"] = pd.to_datetime(missions["start_date"], errors="coerce")
    missions["end_date"] = pd.to_datetime(missions["end_date"], errors="coerce")

    conflicts = []

    # Drop rows where pilot is not assigned
    assigned = missions.dropna(subset=["assigned_pilot"])
    assigned = assigned[assigned["assigned_pilot"] != ""]

    for i in range(len(assigned)):
        for j in range(i + 1, len(assigned)):

            m1 = assigned.iloc[i]
            m2 = assigned.iloc[j]

            # Same pilot?
            if m1["assigned_pilot"] == m2["assigned_pilot"]:

                # Check date overlap
                overlap = not (
                    m1["end_date"] < m2["start_date"] or
                    m2["end_date"] < m1["start_date"]
                )

                if overlap:
                    conflicts.append(
                        f"Pilot {m1['assigned_pilot']} double-booked on "
                        f"{m1['project_id']} and {m2['project_id']}"
                    )

    return conflicts
