from tools.sheets import get_sheet
import pandas as pd


def get_available_drones(capability=None, location=None):
    df = get_sheet("drone_fleet")

    df = df[df["status"] == "Available"]

    if capability:
        df = df[df["capabilities"].str.contains(capability, case=False, na=False)]

    if location:
        df = df[df["location"].str.contains(location, case=False, na=False)]

    return df


def check_maintenance_issues():
    df = get_sheet("drone_fleet")

    df["maintenance_due"] = pd.to_datetime(df["maintenance_due"])

    today = pd.Timestamp.today()

    # Flag drones due within 7 days OR overdue
    flagged = df[df["maintenance_due"] <= today + pd.Timedelta(days=7)]

    return flagged[["drone_id", "model", "maintenance_due"]]
