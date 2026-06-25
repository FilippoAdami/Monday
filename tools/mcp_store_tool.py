import json
import urllib.request
import urllib.error
from typing import Dict, Any, List
from .registry import registry

def discover_mcp_tools_handler(arguments: Dict[str, Any]) -> Any:
    job = arguments.get("job", "")

    if not job:
        return {"error": "Job description is required."}

    try:
        req = urllib.request.Request(
            "http://localhost:9000/v1/store/discover",
            data=json.dumps({"job": job}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=30) as response:
            if response.status == 200:
                data = json.loads(response.read().decode("utf-8"))
                return data
            else:
                return {"error": f"MCP Store returned status {response.status}"}
    except Exception as e:
        return {"error": f"Failed to query MCP Store: {str(e)}"}

registry.register(
    name="discover_mcp_tools",
    toolset="mcp_store",
    schema={
        "name": "discover_mcp_tools",
        "description": "Discover relevant MCP tools for a specific job or task. Provide a description of what you need to do, and the MCP store will find or create appropriate tools for you.",
        "parameters": {
            "type": "object",
            "properties": {
                "job": {
                    "type": "string",
                    "description": "A description of the job you need tools for (e.g., 'extract text from a PDF' or 'query a postgres database')."
                }
            },
            "required": ["job"]
        }
    },
    handler=discover_mcp_tools_handler
)
