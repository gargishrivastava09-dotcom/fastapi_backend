"""Small Quest API built with FastAPI."""
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(title="Quest API")

# In-memory storage: data is cleared whenever the server restarts.
quests: dict[int, dict] = {}


class QuestCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    # hearts must be a whole number from 1 to 3
    hearts: int = Field(ge=1, le=3, strict=True)


@app.get("/", include_in_schema=False)
def home():
    """Serve the test page."""
    return FileResponse(Path(__file__).parent / "static" / "index.html")


@app.post("/quests", status_code=201)
def create_quest(quest: QuestCreate):
    quest_id = len(quests) + 1
    quests[quest_id] = {"id": quest_id, "title": quest.title, "hearts": quest.hearts}
    return {"success": True, "message": "Quest created", "quest": quests[quest_id]}


@app.get("/quests/{quest_id}")
def get_quest(quest_id: int):
    if quest_id not in quests:
        raise HTTPException(status_code=404, detail="Quest not found")
    return {"success": True, "message": "Quest found", "quest": quests[quest_id]}
