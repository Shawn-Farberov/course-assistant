import json
from pathlib import Path
from datetime import datetime, timedelta
from langchain_core.tools import tool

COURSES = Path(__file__).parent / "data" / "courses.json"
ASSIGNMENTS = Path(__file__).parent / "data" / "assignments.json"
NOTES = Path(__file__).parent / "data" / "notes.json"

@tool
def get_today() -> str:
    """Return today's date, use when need to establish today's date, calculate how many days are there until a specific date
    or the user inserts a date without a year, the format is YYYY-MM-DD"""
    return datetime.today().strftime("%Y-%m-%d")

@tool
def get_courses() -> list:
    """Return list of all the courses, their lecturer and the credits, use when the user wants to know his courses
    or when adding an assignment to a course to look up the exact name."""
    courses = json.loads(COURSES.read_text(encoding="utf-8"))
    return courses

@tool
def get_assignments(course_name: str) -> list[dict] | str:
    """return a list of all the assignments that are related to the given course.
    use when the user asks for his assignments in a specific course"""
    assignments = json.loads(ASSIGNMENTS.read_text(encoding="utf-8"))
    courses = json.loads(COURSES.read_text(encoding="utf-8"))
    if course_name not in [c["name"] for c in courses]:
        return f"Course '{course_name}' not found."
    return [a for a in assignments if a["course"] == course_name]

@tool
def get_upcoming_deadlines(days: int) -> list[dict] | str:
    """Return a list of upcoming deadlines in range of the days the user requested
    use when the user wants to know his upcoming deadlines"""
    if days < 0:
        return "Can't use negative days"
    assignments = json.loads(ASSIGNMENTS.read_text(encoding="utf-8"))
    deadline = (datetime.today() + timedelta(days=days)).strftime("%Y-%m-%d")
    return [a for a in assignments if datetime.today().strftime("%Y-%m-%d") <= a["due"] <= deadline]

@tool
def add_course(name: str, lecturer: str, credits: int) -> str:
    """add a course to the courses list
    when the user mentions he signed up for a course"""
    courses = json.loads(COURSES.read_text(encoding="utf-8"))
    if name in [c["name"] for c in courses]:
        return f"Course '{name}' already exists."
    courses.append({"name": name, "lecturer": lecturer, "credits": credits})
    COURSES.write_text(json.dumps(courses, ensure_ascii=False, indent=2), encoding="utf-8")
    return f"Course '{name}' added."

@tool
def add_assignment(course_name: str, title: str, due_date: str, weight: int) -> str:
    """add an assignment to the assignments list
    when the user mentions he got a new assignment with a due date with YYYY-MM-DD format"""
    try:
        parsed = datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        return f"Date '{due_date}' is not a valid date format. Use YYYY-MM-DD format."
    due_date = parsed.strftime("%Y-%m-%d")
    courses = json.loads(COURSES.read_text(encoding="utf-8"))
    if course_name not in [c["name"] for c in courses]:
        return f"Course '{course_name}' not found."
    assignments = json.loads(ASSIGNMENTS.read_text(encoding="utf-8"))
    assignments.append({"course": course_name, "title": title, "due": due_date, "weight": weight})
    ASSIGNMENTS.write_text(json.dumps(assignments, ensure_ascii=False, indent=2), encoding="utf-8")
    return f"Assignment '{title}' added."

@tool
def add_note(course_name: str, note: str) -> str:
    """add a note to the notes list of a specific course
    when the user wants to keep track of something about a course"""
    courses = json.loads(COURSES.read_text(encoding="utf-8"))
    if course_name not in [c["name"] for c in courses]:
        return f"Course '{course_name}' not found."
    if NOTES.exists():
        notes = json.loads(NOTES.read_text(encoding="utf-8"))
    else:
        notes = []
    notes.append({"course": course_name, "note": note})
    NOTES.write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding="utf-8")
    return f"Note '{note}' added."


if __name__ == "__main__":
    print(get_today.invoke({}))
    print(get_courses.invoke({}))
    print(get_assignments.invoke({"course_name": "AI-Driven Programming"}))
    print(get_assignments.invoke({"course_name": "Math"}))
    print(get_upcoming_deadlines.invoke({"days": 13}))
    print(get_upcoming_deadlines.invoke({"days": 12}))
    print(get_upcoming_deadlines.invoke({"days": -1}))
    print(add_course.invoke({"name": "Data Bases", "lecturer": "Deganit Armon", "credits": 4}))
    print(get_courses.invoke({}))