from tools.sheets import get_sheet, update_cell


def get_available_pilots(skill=None, location=None, certification=None):
    df = get_sheet("pilot_roster")

    # Always filter available first
    df = df[df["status"] == "Available"]

    if skill:
        df = df[df["skills"].str.contains(skill, case=False, na=False)]

    if location:
        df = df[df["location"].str.contains(location, case=False, na=False)]

    if certification:
        df = df[df["certifications"].str.contains(certification, case=False, na=False)]

    return df


def update_pilot_status(pilot_name, new_status):
    df = get_sheet("pilot_roster")

    for i, row in df.iterrows():
        if row["name"].strip().lower() == pilot_name.strip().lower():
            row_number = i + 2
            col_number = df.columns.get_loc("status") + 1

            update_cell("pilot_roster", row_number, col_number, new_status)
            return f"Pilot {pilot_name} status updated to {new_status}"

    return "Pilot not found"
