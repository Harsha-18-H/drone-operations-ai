from tools.roster import get_available_pilots
from tools.drones import get_available_drones, check_maintenance_issues
from tools.assignment import recommend_assignment
from tools.conflicts import detect_double_booking


def handle_query(user_input: str):
    text = user_input.lower()

    # Pilot queries
    if "pilot" in text and "available" in text:
        if "bangalore" in text:
            return get_available_pilots(location="Bangalore")
        if "mumbai" in text:
            return get_available_pilots(location="Mumbai")
        return get_available_pilots()

    # Drone queries
    if "drone" in text and "thermal" in text:
        return get_available_drones(capability="Thermal")

    if "drone" in text and "available" in text:
        return get_available_drones()

    # Maintenance
    if "maintenance" in text:
        return check_maintenance_issues()

    # Assignment recommendation
    if "assign" in text or "recommend" in text:
        words = text.split()
        for w in words:
            if w.upper().startswith("PRJ"):
                return recommend_assignment(w.upper())
        return "Please specify a project ID (e.g., PRJ002)"

    # Conflict detection
    if "conflict" in text or "double" in text:
        conflicts = detect_double_booking()
        return conflicts if conflicts else "No conflicts detected"

    return "Sorry, I didn’t understand that request."
