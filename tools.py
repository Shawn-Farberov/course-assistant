import json
from pathlib import Path
from datetime import datetime, timedelta

COURSES = Path(__file__).parent / "data" / "courses.json"
ASSIGNMENTS = Path(__file__).parent / "data" / "assignments.json"


def get_today() -> str:
    """Return today's date, use when need to establish today's date, calculate how many days are there until a specific date
    or the user inserts a date without a year, the format is YYYY-MM-DD"""
    return datetime.today().strftime("%Y-%m-%d")

def get_courses() -> list:
    """Return list of all the courses, their lecturer and the credits, use when the user wants to know his courses
    or when adding an assignment to a course to look up the exact name."""
    courses = json.loads(COURSES.read_text(encoding="utf-8"))
    return courses

def get_assignments(course_name: str) -> list[dict] | str:
    """return a list of all the assignments that are related to the given course.
    use when the user asks for his assignments in a specific course"""
    assignments = json.loads(ASSIGNMENTS.read_text(encoding="utf-8"))
    courses = json.loads(COURSES.read_text(encoding="utf-8"))
    if course_name not in [c["name"] for c in courses]:
        return f"Course '{course_name}' not found."
    return [a for a in assignments if a["course"] == course_name]

def get_upcoming_deadlines(days: int) -> list[dict] | str:
    """Return a list of upcoming deadlines in range of the days the user requested
    use when the user wants to know his upcoming deadlines"""
    if days <= 0:
        return "Can't use negative days"
    assignments = json.loads(ASSIGNMENTS.read_text(encoding="utf-8"))
    deadline = (datetime.today() + timedelta(days=days)).strftime("%Y-%m-%d")
    return [a for a in assignments if datetime.today().strftime("%Y-%m-%d") <= a["due"] <= deadline]



if __name__ == "__main__":
    print(get_today())
    print(get_courses())
    print(get_assignments("AI-Driven Programming"))
    print(get_assignments("Math"))
    print(get_upcoming_deadlines(13))
    print(get_upcoming_deadlines(12))
    print(get_upcoming_deadlines(-1))