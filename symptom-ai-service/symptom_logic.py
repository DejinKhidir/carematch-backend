def get_recommendation(symptom: str):
    symptom = symptom.lower()

    if "anxiety" in symptom or "depressed" in symptom:
        return ("Mental Health", "It sounds like you're dealing with emotional stress. You may benefit from talking to a counselor.")
    elif "chest pain" in symptom or "shortness of breath" in symptom:
        return ("Urgent Care", "You should seek immediate medical attention.")
    elif "headache" in symptom or "fatigue" in symptom:
        return ("General Care", "A general practitioner might be the right choice.")
    else:
        return ("Self Care", "Monitor your symptoms. If things worsen, seek medical help.")
