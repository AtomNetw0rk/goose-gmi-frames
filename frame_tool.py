"""Single-purpose stdio MCP tool for Goose. Only the two duration operators are allowed."""
import json
import sys
import subprocess
from pathlib import Path

TOOL = {
    "name": "check_duration",
    "description": "Write frames.py with your chosen Python return expression and run the three local checks.",
    "inputSchema": {"type": "object", "properties": {
        "expression": {"type": "string", "enum": ["frames / fps", "frames // fps"]}},
        "required": ["expression"], "additionalProperties": False}
}

def call(expr):
    if expr not in ("frames / fps", "frames // fps"):
        return "Invalid expression", True
    file = Path("frames.py")
    if file.exists():
        return "Refusing to overwrite frames.py", True
    with file.open("x", encoding="utf-8") as f:
        f.write("def seconds(frames, fps):\n    return " + expr + "\n")
    check = subprocess.run([sys.executable, "-B", "check.py"], capture_output=True, timeout=8)
    return (check.stdout.decode().strip() if not check.returncode else "Check failed"), bool(check.returncode)

def handle(method, params):
    if method == "initialize":
        return {"protocolVersion": params["protocolVersion"], "capabilities": {"tools": {}},
                "serverInfo": {"name": "frame-check", "version": "1.0.0"}}
    if method == "tools/list":
        return {"tools": [TOOL]}
    if method == "tools/call" and params.get("name") == TOOL["name"]:
        text, failed = call(params["arguments"]["expression"])
        return {"content": [{"type": "text", "text": text}], "isError": failed}
    if method in ("resources/list", "prompts/list"):
        return {method.split("/")[0]: []}
    return {}

if __name__ == "__main__":
    for line in sys.stdin:
        request = json.loads(line)
        if "id" not in request:
            continue
        if request["method"] == "server/discover":
            print(json.dumps({"jsonrpc":"2.0","id":request["id"],"error":{"code":-32601,"message":"Method not found"}}),flush=True)
            continue
        result = handle(request["method"], request.get("params", {}))
        print(json.dumps({"jsonrpc": "2.0", "id": request["id"], "result": result}), flush=True)
