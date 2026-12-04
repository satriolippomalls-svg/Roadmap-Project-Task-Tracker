import typer
import json
from datetime import datetime

app = typer.Typer()
now = datetime.now().isoformat()

@app.callback()
def main():
    """Task Tracker CLI"""

@app.command()
def add(desc: str):
    """Add new task"""
    print(f"Adding: {desc}")
    data = {
        "id": 1,
        "description" : desc,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }

    # write json
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    app()