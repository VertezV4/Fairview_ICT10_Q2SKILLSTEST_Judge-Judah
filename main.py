from pyscript import document

subjects = {
    "math": {
        "name": "Mathematics",
        "description": "Study of numbers, equations, and logical thinking.",
        "schedule": "Monday to Friday 8:00–9:00 AM",
        "teacher": "Mr. Lucas Reyes",
        "units": 3,
        "type": "Academic"
    },
    "english": {
        "name": "English",
        "description": "Language, literature, and communication skills.",
        "schedule": "Monday to Friday 9:00–10:00 AM",
        "teacher": "Ms. Santos",
        "units": 3,
        "type": "Academic"
    },
    "science": {
        "name": "Science",
        "description": "Study of nature, experiments, and discoveries.",
        "schedule": "Tuesday and Thursday 10:00–11:30 AM",
        "teacher": "Mr. Fateh",
        "units": 4,
        "type": "Academic"
    },
    "history": {
        "name": "History",
        "description": "Past events, cultures, and civilizations.",
        "schedule": "Wednesday 1:00–3:00 PM",
        "teacher": "Mr. Paolo Cruz",
        "units": 2,
        "type": "Academic"
    },
    "pe": {
        "name": "Physical Education",
        "description": "Physical fitness and sports activities.",
        "schedule": "Friday 2:00–4:00 PM",
        "teacher": "Mr. Lebron James",
        "units": 1,
        "type": "Practical"
    },
    "ict": {
        "name": "ICT",
        "description": "Basic computing and digital literacy.",
        "schedule": "Monday and Thursday 1:00–2:30 PM",
        "teacher": "Mr. Ely Defensor",
        "units": 2,
        "type": "Technical"
    }
}

def show_subject_info(event=None):
    key = document.getElementById("subjectSelect").value
    subject = subjects.get(key)

    if subject == None:
        msg = "Subject not available"
    else:
        msg = (
            f"📚 Subject: {subject['name']}\n"
            f"📝 Description: {subject['description']}\n"
            f"🕒 Schedule: {subject['schedule']}\n"
            f"👩‍🏫 Teacher: {subject['teacher']}\n"
            f"📊 Units: {subject['units']}\n"
            f"🏷️ Type: {subject['type']}"
        )

    document.getElementById("output").innerText = msg