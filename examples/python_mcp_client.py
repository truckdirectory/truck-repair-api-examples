"""Call the Truck Repair Directory MCP server from Python with plain HTTP (no SDK). pip install requests"""
import json
import requests

MCP = "https://truckrepairdirectory.com/mcp"
HEADERS = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}


def call(tool, arguments, rid=1):
    body = {"jsonrpc": "2.0", "id": rid, "method": "tools/call", "params": {"name": tool, "arguments": arguments}}
    r = requests.post(MCP, headers=HEADERS, data=json.dumps(body), timeout=30)
    r.raise_for_status()
    return "\n".join(c.get("text", "") for c in r.json()["result"]["content"])


if __name__ == "__main__":
    print(call("find_truck_service", {"location": "I-80 exit 173 WY", "service": "mobile-truck-repair"}))
    print(call("breakdown_help", {"problem": "air leak, can't build air", "location": "Laredo, TX"}, 2))
