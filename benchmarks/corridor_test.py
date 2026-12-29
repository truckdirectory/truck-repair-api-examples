"""Reproducible corridor test for the Truck Repair Directory MCP server. Run: python corridor_test.py  (pip install requests)

Rural interstate exits often have no truck mechanic inside a city-limit radius. The server then adds mechanics that
work along the same interstate (marked "Dispatches from"). These checks call the live server and fail if that stops working.
"""
import json
import sys
import requests

MCP = "https://truckrepairdirectory.com/mcp"
H = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}

CASES = [
    # (location, service, text that must appear in the answer)
    ("I-80 exit 173 WY", "mobile-truck-repair", "Dispatches from"),   # Wamsutter, WY: nearest mechanics are ~40 mi away along I-80
    ("I-40 exit 70 TX", "mobile-truck-repair", "Amarillo"),          # city exit: local results
]


def call(location, service):
    b = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "find_truck_service", "arguments": {"location": location, "service": service}}}
    r = requests.post(MCP, headers=H, data=json.dumps(b), timeout=30)
    r.raise_for_status()
    return "\n".join(c.get("text", "") for c in r.json()["result"]["content"])


def main():
    bad = 0
    for loc, svc, must in CASES:
        txt = call(loc, svc)
        ok = must in txt
        bad += not ok
        print(("PASS" if ok else "FAIL"), loc, svc, "- expects:", must)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
