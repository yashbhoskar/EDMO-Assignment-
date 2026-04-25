from langchain_core.tools import tool

PROGRAMS = {
    "Computer Science": {
        "duration": "2 years",
        "tuition": "$45,000/year",
        "prerequisites": [
            "Bachelor's in CS or related field",
            "GRE score 310+",
            "TOEFL 100+ for international students",
        ],
    },
    "Data Science": {
        "duration": "1.5 years",
        "tuition": "$42,000/year",
        "prerequisites": [
            "Bachelor's in any quantitative field",
            "Programming experience in Python or R",
            "Statistics coursework",
        ],
    },
    "Business Administration": {
        "duration": "2 years",
        "tuition": "$55,000/year",
        "prerequisites": [
            "Bachelor's degree",
            "GMAT 600+ or GRE equivalent",
            "2+ years work experience",
        ],
    },
}

APPLICANTS = {
    "APP-1042": {
        "name": "Rohit Sharma",
        "program": "Computer Science",
        "status": "Documents Pending",
        "next_step": "Submit official transcripts and TOEFL score",
    },
    "APP-1043": {
        "name": "Virat Kohli",
        "program": "Data Science",
        "status": "Under Review",
        "next_step": "Wait for committee decision by Dec 15",
    },
    "APP-1044": {
        "name": "Sachin Tendulkar",
        "program": "Business Administration",
        "status": "Accepted",
        "next_step": "Confirm enrollment by paying deposit before Jan 31",
    },
}

DEADLINES = {
    "Computer Science": {
        "application_deadline": "Nov 30, 2026",
        "document_submission_deadline": "Dec 15, 2026",
        "decision_notification_date": "Feb 1, 2027",
    },
    "Data Science": {
        "application_deadline": "Dec 1, 2026",
        "document_submission_deadline": "Dec 20, 2026",
        "decision_notification_date": "Feb 10, 2027",
    },
    "Business Administration": {
        "application_deadline": "Oct 31, 2026",
        "document_submission_deadline": "Nov 15, 2026",
        "decision_notification_date": "Jan 15, 2027",
    },
}

PROGRAM_ALIASES = {
    "cs": "Computer Science",
    "computer science": "Computer Science",
    "comp sci": "Computer Science",
    "ds": "Data Science",
    "data science": "Data Science",
    "mba": "Business Administration",
    "business administration": "Business Administration",
    "business admin": "Business Administration",
    "business": "Business Administration",
}


def _resolve_program(program_name):
    if not program_name:
        return None
    return PROGRAM_ALIASES.get(program_name.strip().lower())


@tool
def get_program_info(program_name: str) -> dict:
    """Get duration, tuition, and prerequisites for a graduate program.
    Accepts the full name or aliases like "CS" or "MBA"."""
    canonical = _resolve_program(program_name)
    if canonical is None:
        return {"error": "Program not found", "available_programs": list(PROGRAMS.keys())}
    info = PROGRAMS[canonical]


    return {
        "program": canonical,
        "duration": info["duration"],
        "tuition": info["tuition"],
        "prerequisites": info["prerequisites"],
    }


@tool
def check_application_status(applicant_id: str) -> dict:
    """Look up an applicant's current status and next step by ID (e.g. "APP-1042")."""
    if not applicant_id:

        return {"error": "Applicant ID not found"}
    

    key = applicant_id.strip().upper()
    record = APPLICANTS.get(key)
    if record is None:

        return {"error": "Applicant ID not found"}
    

    return {
        "applicant_id": key,
        "name": record["name"],
        "program": record["program"],
        "status": record["status"],
        "next_step": record["next_step"],
    }


@tool
def get_deadlines(program_name: str) -> dict:
    """Get application, document, and decision dates for a program.
    Accepts the full name or aliases like "CS" or "MBA"."""
    canonical = _resolve_program(program_name)
    if canonical is None:
        return {"error": "Program not found", "available_programs": list(DEADLINES.keys())}
    dates = DEADLINES[canonical]
    return {
        "program": canonical,
        "application_deadline": dates["application_deadline"],
        "document_submission_deadline": dates["document_submission_deadline"],
        "decision_notification_date": dates["decision_notification_date"],
    }
