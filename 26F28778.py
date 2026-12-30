# File name: 26F28778.py
# Version: v1.1.0 (CR-01: Urgency validation & emergency capacity overflow alert)
# Student: Nasser Said Alhajri (26F28778)

def process_patient_queue(patients, max_slots):
    if max_slots < 0:
        raise ValueError("max_slots cannot be negative")

    admitted = []
    waitlist = []
    warnings = []
    slots_used = 0

    if not patients:
        return {"admitted": admitted, "waitlist": waitlist, "warnings": warnings}

    for patient in patients:
        urgency = patient.get("urgency", 3)
        if urgency not in {1, 2, 3}:
            raise ValueError(f"Invalid urgency level {urgency} for patient {patient.get('name')}")

        if urgency == 1:
            admitted.insert(0, patient["name"])
            slots_used += 1
            if slots_used > max_slots:
                warnings.append(f"Capacity exceeded by emergency patient: {patient['name']}")
        elif slots_used < max_slots:
            admitted.append(patient["name"])
            slots_used += 1
        else:
            waitlist.append(patient["name"])

    return {"admitted": admitted, "waitlist": waitlist, "warnings": warnings}
