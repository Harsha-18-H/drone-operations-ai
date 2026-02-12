from tools.sheets import get_sheet, update_cell
from tools.roster import get_available_pilots
from tools.drones import get_available_drones, check_maintenance_issues


def recommend_assignment(mission_id):
    missions = get_sheet("missions")
    mission_row = missions[missions["project_id"] == mission_id]

    if mission_row.empty:
        return "Mission not found"

    mission = mission_row.iloc[0]

    location = mission["location"]
    required_skill = mission["required_skills"]

    pilots = get_available_pilots(skill=required_skill, location=location)
    drones = get_available_drones(location=location)

    maintenance_blocked = check_maintenance_issues()["drone_id"].tolist()
    drones = drones[~drones["drone_id"].isin(maintenance_blocked)]

    if pilots.empty:
        return "No suitable pilot available"

    if drones.empty:
        return "No suitable drone available"

    return {
        "mission": mission_id,
        "pilot": pilots.iloc[0]["name"],
        "drone": drones.iloc[0]["drone_id"]
    }
