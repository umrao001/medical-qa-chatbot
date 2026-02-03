medical_entities = {
    "symptoms": ["fever", "pain", "cough", "headache", "fatigue"],
    "diseases": ["diabetes", "cancer", "covid", "asthma", "hypertension"],
    "treatments": ["insulin", "chemotherapy", "antibiotics", "surgery"]
}

def extract_entities(text):
    found = {}
    text = text.lower()

    for category, words in medical_entities.items():
        found[category] = [w for w in words if w in text]

    return found
