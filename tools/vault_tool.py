import json
import urllib.request
import urllib.error
import urllib.parse
from typing import Dict, Any, List
from .registry import registry

def query_vault_handler(arguments: Dict[str, Any]) -> Any:
    query = arguments.get("query", "")
    limit = arguments.get("limit", 5)

    if not query:
        return {"error": "Query string is required."}

    try:
        req = urllib.request.Request(
            f"http://localhost:8081/api/query?q={urllib.parse.quote(query)}&limit={limit}",
            method="GET"
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            if response.status == 200:
                data = json.loads(response.read().decode("utf-8"))
                return data
            else:
                return {"error": f"Vault returned status {response.status}"}
    except Exception as e:
        return {"error": f"Failed to query vault: {str(e)}"}

registry.register(
    name="query_vault",
    toolset="vault",
    schema={
        "name": "query_vault",
        "description": "Query the user's Obsidian memory vault using natural language to retrieve relevant notes, instructions, and context.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query to run against the Obsidian vault (e.g., 'What is my goal?' or 'How do I connect to the DB?')."
                },
                "limit": {
                    "type": "integer",
                    "description": "The maximum number of results to return.",
                    "default": 5
                }
            },
            "required": ["query"]
        }
    },
    handler=query_vault_handler
)
