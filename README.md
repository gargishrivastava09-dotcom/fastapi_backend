# Quest API

A small FastAPI backend with a simple test page.

## Endpoints

| Method | Path | Success | Errors |
|---|---|---|---|
| POST | `/quests` | 201 | 422 if `hearts` is not a whole number from 1 to 3, or `title` is empty or over 100 characters |
| GET | `/quests/{quest_id}` | 200 | 404 if the ID is unknown |

Example request body:

```json
{ "title": "Find the key", "hearts": 2 }
```

## Run

Requires Python 3.9 or newer.

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

- Test page: http://127.0.0.1:8000
- Interactive API docs: http://127.0.0.1:8000/docs

## Test from the command line

Keep the server running, open a second terminal and run:

```bash
python test_api.py
```

## Note

Quests are stored in memory, so they are cleared when the server restarts.

This project was created with the help of an AI assistant.
