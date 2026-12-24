from dotenv import load_dotenv
from langchain.agents import create_agent

from tools import (
    add_assignment,
    add_course,
    add_note,
    get_assignments,
    get_courses,
    get_today,
    get_upcoming_deadlines,
)

load_dotenv()

SYSTEM_PROMPT = ("You are a curriculum personal assistant for a college student. "
                 "you have access to different tools to help you answer questions. "
                 "about the students courses and assignments. "
                 "you are also capable of adding courses and assignments. "
                 "always answer with the same language the student used. "
                 "Dont add a course that already exists. "
                 "don't add an assignment to a course that doesn't exist. ")

agent = create_agent(model="claude-sonnet-4-6",
                     tools= [add_assignment,
                            add_course,
                            add_note,
                            get_assignments,
                            get_courses,
                            get_today,
                            get_upcoming_deadlines,],
                     system_prompt=SYSTEM_PROMPT)

REQUESTS = [
    "אילו קורסים אני לומד?",
    "הוסיפו את הקורס אתיקה, מרצה ד״ר דוד שטטר, 2 נק״ז",
    "לקורס אתיקה הוסיפו מטלה 'תרגיל בית 1' לתאריך 15.1, משקל 10",
    "הוסיפו את הקורס אתיקה שוב",
    "לקורס מערכות הפעלה הוסיפו מטלה 'תרגיל 1' לתאריך 20.1, משקל 5",
    "מה צריך להגיש בחודש הקרוב?",
]


def run(request: str) -> None:
    print(f"\nUser: {request}")
    result = agent.invoke({"messages": [{"role": "user", "content": request}]})
    for message in result["messages"]:
        if hasattr(message, "tool_calls"):
            for tool_call in message.tool_calls:
                print(f"Tool: {tool_call}")
    print(f"LLM: {result['messages'][-1].content}")

if __name__ == "__main__":
    for request in REQUESTS:
        run(request)
