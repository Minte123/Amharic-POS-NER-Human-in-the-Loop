HUMAN_LABELS = {
    "ኢትዮጵያ": "LOC",
    "አዲስ አበባ": "LOC"
}

def apply_human_feedback(entities):
    corrected = []
    for ent in entities:
        label = HUMAN_LABELS.get(ent["word"], ent["entity_group"])
        ent["corrected_label"] = label
        corrected.append(ent)
    return corrected