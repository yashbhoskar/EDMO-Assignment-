import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.tools import check_application_status, get_deadlines, get_program_info


def _invoke(tool_obj, **kwargs):
    return tool_obj.invoke(kwargs)


def test_get_program_info_hit():
    result = _invoke(get_program_info, program_name="Computer Science")
    assert result["program"] == "Computer Science"
    assert result["duration"] == "2 years"
    assert result["tuition"] == "$45,000/year"
    assert "GRE score 310+" in result["prerequisites"]


def test_get_program_info_alias_cs():
    result = _invoke(get_program_info, program_name="cs")
    assert result["program"] == "Computer Science"
    assert "error" not in result


def test_get_program_info_alias_mba():
    result = _invoke(get_program_info, program_name="MBA")
    assert result["program"] == "Business Administration"
    assert result["tuition"] == "$55,000/year"


def test_get_program_info_miss():
    result = _invoke(get_program_info, program_name="Underwater Basket Weaving")
    assert result["error"] == "Program not found"
    assert "Computer Science" in result["available_programs"]


def test_check_application_status_hit():
    result = _invoke(check_application_status, applicant_id="APP-1042")
    assert result["applicant_id"] == "APP-1042"
    assert result["name"] == "Rohit Sharma"
    assert result["program"] == "Computer Science"
    assert result["status"] == "Documents Pending"
    assert "transcripts" in result["next_step"]


def test_check_application_status_case_and_whitespace():
    print("checking applicant id with weird case + spaces...")
    result = _invoke(check_application_status, applicant_id="  app-1043  ")
    assert result["applicant_id"] == "APP-1043"
    assert result["name"] == "Virat Kohli"


def test_check_application_status_miss():
    print("checking unknown applicant id...")
    result = _invoke(check_application_status, applicant_id="APP-9999")
    assert result == {"error": "Applicant ID not found"}


def test_get_deadlines_hit():
    print("<<<YASH>>> deadlline.")
    result = _invoke(get_deadlines, program_name="Data Science")
    assert result["program"] == "Data Science"
    assert result["application_deadline"] == "Dec 1, 2026"
    assert result["document_submission_deadline"] == "Dec 20, 2026"
    assert result["decision_notification_date"] == "Feb 10, 2027"


def test_get_deadlines_miss():
    print("checking unknown program for deadlines...")
    result = _invoke(get_deadlines, program_name="Astrology")
    assert result["error"] == "Program not found"
    assert "Computer Science" in result["available_programs"]


if __name__ == "__main__":
    test_get_program_info_hit()
    test_get_program_info_alias_cs()
    test_get_program_info_alias_mba()
    test_get_program_info_miss()
    test_check_application_status_hit()
    test_check_application_status_case_and_whitespace()
    test_check_application_status_miss()
    test_get_deadlines_hit()
    test_get_deadlines_miss()
    print("looks good")
