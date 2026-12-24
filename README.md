# Course Assistant

A terminal assistant for managing courses, assignments and notes in natural language, in Hebrew or English. You write a request, the LLM decides which tools to use, and the tools read or update the JSON files in `data/`.

Part 1 of the rolling project: Tool Calling.

## Requirements

- Python 3.11 or newer
- An Anthropic API key

## Setup

1. Clone the repository and go into it:

   ```bash
   git clone https://github.com/Shawn-Farberov/course-assistant.git
   cd course-assistant
   ```

2. Create and activate a virtual environment.

   macOS / Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Windows:

   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a file named `.env` in the project folder with your API key. It is ignored by git.

   ```
   ANTHROPIC_API_KEY=your-key-here
   ```

## Running

| What | Command |
|---|---|
| Test the tools directly, without the LLM | `python tools.py` |
| Run the agent on the six stage 3 requests | `python agent.py` |
| Run the stage 6 follow-up questions | `python -c "import agent; [agent.run(q) for q in agent.FOLLOW_UP]"` |

`tools.py` and `agent.py` change the files in `data/`. To go back to the starting data:

```bash
git restore data/
```

### The manual loop (stage 2)

`manual_loop.py` calls the tools as plain functions, so it stopped working when they got the `@tool` decorator in stage 3. To run it, go back to the stage 2 commit, and return to `main` afterwards:

```bash
git checkout 5c8b156
python manual_loop.py
git checkout main
```

## Files

| File | Purpose |
|---|---|
| `tools.py` | The seven tools. They also enforce the rules: no duplicate courses, and no assignments for a course that does not exist |
| `manual_loop.py` | Stage 2: the tool-calling loop written by hand with the Anthropic SDK |
| `agent.py` | Stages 3 to 6: the LangChain agent and the requests |
| `data/courses.json`, `data/assignments.json` | The starting data |
| `data/notes.json` | Created the first time a note is added. Ignored by git |
