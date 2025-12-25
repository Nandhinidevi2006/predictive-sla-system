def predict_sla_risk(pending_tasks, staff_count):
    if staff_count == 0:
        return "High Risk"
    ratio = pending_tasks / staff_count
    if ratio > 50:
        return "High Risk"
    elif ratio > 25:
        return "Medium Risk"
    else:
        return "Low Risk"
