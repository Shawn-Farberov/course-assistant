from anthropic import Anthropic
from dotenv import load_dotenv

from tools import get_today, get_courses, get_assignments

load_dotenv()

client = Anthropic()
MODEL = "claude-sonnet-4-6"


tools = [
    {
        "name": "get_today",
        "description": "Return today's date, use when need to establish today's date, calculate how many days are there until a specific date "
                       "or the user inserts a date without a year, the format is YYYY-MM-DD",
        "input_schema": {
            "type": "object",
            "properties": {},
        },
    },
    {
        "name": "get_courses",
        "description": "Return list of all the courses, their lecturer and the credits, use when the user wants to know his courses "
                       "or when adding an assignment to a course to look up the exact name.",
        "input_schema": {
            "type": "object",
            "properties": {},
        },
    },
    {
        "name": "get_assignments",
        "description": "return a list of all the assignments that are related to the given course. "
                       "use when the user asks for his assignments in a specific course",
        "input_schema": {
            "type": "object",
            "properties": {
                "course_name": {"type": "string"},
            },
            "required": ["course_name"],
        },
    },
]

tool_impls = {
    "get_today": get_today,
    "get_courses": get_courses,
    "get_assignments": get_assignments,
}


# Part 3 (slides 24-25): the loop
def run_with_tools(user_message: str) -> str:
    messages = [{"role": "user", "content": user_message}]
    llm_calls = 0
    total_input_tokens = 0

    while True:
        response = client.messages.create(model=MODEL, max_tokens=1024, tools=tools, messages=messages)
        llm_calls += 1
        total_input_tokens += response.usage.input_tokens
        print(f"1- stop reason: {response.stop_reason}, input tokens: {response.usage.input_tokens}")
        if response.stop_reason == "end_turn":
            print(f"llm calls: {llm_calls}, total input tokens: {total_input_tokens}")
            return "".join(block.text for block in response.content if block.type == "text")
        messages.append({"role": "assistant", "content": response.content})
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f" -> calling {block.name}({block.input})")
                result = tool_impls[block.name](**block.input)
                tool_results.append({"type": "tool_result", "tool_use_id": block.id, "content": str(result)})
        messages.append({"role": "user", "content": tool_results})



if __name__ == "__main__":
    for request in [
        "אילו קורסים אני לומד?",
        "כמה מטלות יש לי בסך הכול, בכל הקורסים?",
    ]:
        print(f"\nUser: {request}")
        print(f"LLM: {run_with_tools(request)}")
