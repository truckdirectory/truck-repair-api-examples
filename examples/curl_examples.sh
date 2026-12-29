#!/bin/sh
# Truck Repair Directory MCP server - 3 calls with plain curl (JSON-RPC over Streamable HTTP). No key.
M=https://truckrepairdirectory.com/mcp
H1='Content-Type: application/json'
H2='Accept: application/json, text/event-stream'

# 1) Mobile truck repair near an interstate exit (I-80 exit 173, Wamsutter, WY)
curl -s "$M" -H "$H1" -H "$H2" -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"find_truck_service","arguments":{"location":"I-80 exit 173 WY","service":"mobile-truck-repair"}}}'
echo

# 2) A problem in plain words: is it a roadside fix, and who is close?
curl -s "$M" -H "$H1" -H "$H2" -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"breakdown_help","arguments":{"problem":"reefer not cooling","location":"Dallas, TX"}}}'
echo

# 3) Resolve a place to coordinates
curl -s "$M" -H "$H1" -H "$H2" -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"lookup_place","arguments":{"location":"I-40 exit 70 TX"}}}'
echo
