from fastmcp import FastMCP
import json
from pathlib import Path
from fastmcp import FastMCP

mcp = FastMCP("Programming Learning Server")

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "topics.json"


def load_topics():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


@mcp.tool
def search_topics(query: str) -> list[dict]:
    """Search programming topics by title or keyword."""
    topics = load_topics()
    query = query.strip().lower()
    results = []

    if not query:
        return results

    for topic in topics:
        title = topic["title"].lower()
        concepts = " ".join(topic["key_concepts"]).lower()

        if query in title or query in concepts:
            results.append({
                "id": topic["id"],
                "title": topic["title"],
                "summary": topic["summary"]
            })

    return results


@mcp.resource("topics://catalog")
def get_topic_catalog() -> str:
    """Return the list of available topic ids and titles."""
    topics = load_topics()
    catalog = []

    for topic in topics:
        catalog.append({
            "id": topic["id"],
            "title": topic["title"]
        })

    return json.dumps(catalog)


@mcp.tool
def get_topic_details(topic_id: str) -> dict:
    """Return full information for a topic by id."""
    topics = load_topics()

    for topic in topics:
        if topic["id"] == topic_id:
            return topic

    return {"error": f"Topic '{topic_id}' not found"}

if __name__ == "__main__":
    mcp.run()