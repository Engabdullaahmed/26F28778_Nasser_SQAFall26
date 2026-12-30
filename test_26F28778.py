# File name: 26F28778.py
# Version: v1.0.0 (Baseline - BR-02 Priority Queue Assignment)
# Student: Nasser Said Alhajri (26F28778)

def process_patient_queue(patients, max_slots):
    """
    Assigns patients to clinic slots based on urgency:
    1 = Emergency, 2 = Urgent, 3 = Regular.
    """
    admitted = []
    waitlist = []
    slots_used = 0

    if not patients:                                # Node 2
        return {"admitted": admitted, "waitlist": waitlist}  # Node 3

    for patient in patients:                        # Node 5 (after init Node 4)
        urgency = patient.get("urgency", 3)         # Node 6

        if urgency == 1:                            # Node 7 (Emergency)
            admitted.insert(0, patient["name"])     # Node 8
            slots_used += 1
        elif slots_used < max_slots:                # Node 9
            admitted.append(patient["name"])        # Node 10
            slots_used += 1
        else:
            waitlist.append(patient["name"])        # Node 11

    return {"admitted": admitted, "waitlist": waitlist}      # Node 12


if __name__ == "__main__":
    sample_patients = [
        {"name": "Ali", "urgency": 3},
        {"name": "Sara", "urgency": 1},
        {"name": "Omar", "urgency": 2},
    ]
    print("v1.0.0 Output:", process_patient_queue(sample_patients, 2))